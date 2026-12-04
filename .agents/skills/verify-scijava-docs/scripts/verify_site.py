#!/usr/bin/env python3
"""End-to-end verification driver for the scijava.org Zensical documentation site.

Builds or inspects the generated site/ output in an isolated ephemeral HTTP
server using headless Chromium (system Chrome, Edge, or Playwright Chromium),
runs quantitative Mermaid diagram readability checks, captures light and dark
screenshots for visual review, and exercises search, navigation, theme toggle,
and legacy static passthrough URLs.
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parents[4]
SITE_DIR = ROOT / "site"
PASSTHROUGH_DIRS = {"roi-model", "scijava-common", "assets"}

# Empirically calibrated readability thresholds against Zensical's ~688px
# desktop reading column (1280x900 viewport, 16px base Mermaid node font).
MIN_FAIL_SCALE = 0.72
MIN_WARN_SCALE = 0.85
MIN_FAIL_FONT_PX = 11.5
MIN_WARN_FONT_PX = 13.0
MIN_QUADRANT_COV_MULTI_CLUSTER = 0.05
MIN_TOTAL_COV_MULTI_CLUSTER = 0.45
MAX_EDGE_SPAN_RATIO = 0.65
LONG_DETOUR_EDGE_PX = 450.0
MAX_DETOUR_RATIO = 1.45
MAX_CLIP_OVERFLOW_PX = 3.0
MAX_CENTER_OFFSET_PX = 8.0

SHADOW_HOOK_JS = """
const origAttachShadow = Element.prototype.attachShadow;
Element.prototype.attachShadow = function(init) {
    const sr = origAttachShadow.call(this, { ...init, mode: 'open' });
    this.__verifyShadowRoot = sr;
    return sr;
};
"""

MERMAID_METRICS_JS = """() => {
    return [...document.querySelectorAll('div.mermaid')].map((host, idx) => {
        const sr = host.__verifyShadowRoot;
        const svg = sr ? sr.querySelector('svg') : host.querySelector('svg');
        const hostRect = host.getBoundingClientRect();
        if (!svg) {
            return {
                idx,
                rendered: false,
                syntaxError: true,
                errorText: host.textContent.trim().slice(0, 120),
            };
        }
        const svgRect = svg.getBoundingClientRect();
        const vb = svg.viewBox && svg.viewBox.baseVal;
        const vbW = vb && vb.width ? vb.width : svgRect.width;
        const vbH = vb && vb.height ? vb.height : svgRect.height;
        const scale = vbW > 0 ? svgRect.width / vbW : 1;
        const rawText = svg.textContent || '';
        const syntaxError = /Syntax error in text/i.test(rawText);

        const nodes = [...svg.querySelectorAll('g.node')].map(n => {
            const labelEl = n.querySelector('.nodeLabel, text');
            const fs = labelEl ? parseFloat(getComputedStyle(labelEl).fontSize) : 16;
            const nodeRect = n.getBoundingClientRect();
            const labelRect = labelEl ? labelEl.getBoundingClientRect() : nodeRect;
            const overflowX = Math.max(0, labelRect.right - nodeRect.right, nodeRect.left - labelRect.left);
            const overflowY = Math.max(0, labelRect.bottom - nodeRect.bottom, nodeRect.top - labelRect.top);
            const lineHeight = labelEl ? (parseFloat(getComputedStyle(labelEl).lineHeight) || fs * 1.2) : fs * 1.2;
            const estLines = Math.max(1, Math.round(labelRect.height / Math.max(1, lineHeight * scale)));
            return {
                label: n.textContent.trim().replace(/\\s+/g, ' '),
                fontSize: isNaN(fs) ? 16 : fs,
                overflowPx: +Math.max(overflowX, overflowY).toFixed(1),
                estLines,
                renW: Math.round(nodeRect.width),
                renH: Math.round(nodeRect.height),
            };
        });

        const fontSizes = nodes.map(n => n.fontSize).sort((a, b) => a - b);
        const medianFont = fontSizes.length ? fontSizes[Math.floor(fontSizes.length / 2)] : 16;
        const clusters = [...svg.querySelectorAll('g.cluster')];

        const edges = [...svg.querySelectorAll('path.flowchart-link, .edgePath path')].map(p => {
            const len = p.getTotalLength();
            if (!len || !isFinite(len)) return null;
            const s = p.getPointAtLength(0);
            const e = p.getPointAtLength(len);
            const dist = Math.hypot(e.x - s.x, e.y - s.y);
            return {
                len: Math.round(len),
                dist: Math.round(dist),
                detour: dist > 1 ? +(len / dist).toFixed(2) : 1.0,
            };
        }).filter(Boolean);

        const links = [...svg.querySelectorAll('a')].map(a =>
            a.getAttribute('href') || a.getAttribute('xlink:href') || ''
        ).filter(Boolean);

        const boxEls = [...svg.querySelectorAll('g.cluster > rect, g.node')];
        const boxes = boxEls.map(el => {
            const r = el.getBoundingClientRect();
            return {
                x1: Math.max(0, r.left - svgRect.left),
                y1: Math.max(0, r.top - svgRect.top),
                x2: Math.min(svgRect.width, r.right - svgRect.left),
                y2: Math.min(svgRect.height, r.bottom - svgRect.top),
            };
        });
        const gridN = 20;
        const qHit = [0, 0, 0, 0];
        const qTot = [0, 0, 0, 0];
        if (svgRect.width > 0 && svgRect.height > 0) {
            for (let gy = 0; gy < gridN; gy++) {
                const py = (gy + 0.5) * svgRect.height / gridN;
                for (let gx = 0; gx < gridN; gx++) {
                    const px = (gx + 0.5) * svgRect.width / gridN;
                    const qi = (py >= svgRect.height / 2 ? 2 : 0) + (px >= svgRect.width / 2 ? 1 : 0);
                    qTot[qi]++;
                    if (boxes.some(b => px >= b.x1 && px <= b.x2 && py >= b.y1 && py <= b.y2)) {
                        qHit[qi]++;
                    }
                }
            }
        }
        const quadCov = qHit.map((h, i) => qTot[i] ? +(h / qTot[i]).toFixed(2) : 0);
        const totalCov = +(qHit.reduce((a, b) => a + b, 0) / (gridN * gridN)).toFixed(2);

        const hostCenter = hostRect.left + hostRect.width / 2;
        const svgCenter = svgRect.left + svgRect.width / 2;
        const centerOffsetPx = hostRect.width - svgRect.width > 20
            ? +Math.abs(svgCenter - hostCenter).toFixed(1)
            : 0;

        return {
            idx,
            rendered: true,
            syntaxError,
            hostW: Math.round(hostRect.width),
            svgW: Math.round(svgRect.width),
            svgH: Math.round(svgRect.height),
            vbW: Math.round(vbW),
            vbH: Math.round(vbH),
            scale: +scale.toFixed(2),
            effectiveFontPx: +(medianFont * scale).toFixed(1),
            centerOffsetPx,
            aspectRatio: svgRect.height > 0 ? +(svgRect.width / svgRect.height).toFixed(2) : 0,
            nodeCount: nodes.length,
            clusterCount: clusters.length,
            linkCount: links.length,
            links,
            quadCov,
            totalCov,
            clippedNodes: nodes.filter(n => n.overflowPx > 3.0),
            wrappedNodes: nodes.filter(n => n.estLines > 1).map(n => n.label),
            longestEdges: edges.sort((a, b) => b.len - a.len).slice(0, 5),
        };
    });
}"""


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return


class _ReuseTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


@contextmanager
def serve_site(site_dir: Path) -> Iterator[str]:
    """Serve site_dir on an ephemeral localhost port and shut down cleanly."""
    handler = functools.partial(_QuietHandler, directory=str(site_dir.resolve()))
    with _ReuseTCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{port}"
        finally:
            httpd.shutdown()


def launch_browser(playwright: Any) -> tuple[Any, str]:
    """Launch headless Chromium via installed Chrome, Edge, or Playwright bundle."""
    errors: list[str] = []
    for channel in ("chrome", "msedge", None):
        label = channel or "chromium"
        try:
            kwargs = {"channel": channel} if channel else {}
            browser = playwright.chromium.launch(**kwargs)
            return browser, f"{label} {browser.version}"
        except Exception as exc:
            errors.append(f"{label}: {exc}")
    raise RuntimeError(
        "Unable to launch a headless Chromium browser. Tried: " + "; ".join(errors)
    )


def default_evidence_dir() -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = Path(tempfile.gettempdir()) / "verify-scijava-docs" / f"{stamp}-{os.getpid()}"
    out.mkdir(parents=True, exist_ok=True)
    return out


def discover_doc_pages(site_dir: Path) -> list[str]:
    """Return URL paths for built Zensical pages, excluding legacy passthroughs."""
    pages: list[str] = []
    for html in sorted(site_dir.rglob("index.html")):
        rel = html.relative_to(site_dir)
        if rel.parts and rel.parts[0] in PASSTHROUGH_DIRS:
            continue
        if len(rel.parts) == 1:
            pages.append("/")
        else:
            pages.append("/" + "/".join(rel.parts[:-1]) + "/")
    return pages


def slug_for_page(page_path: str) -> str:
    stripped = page_path.strip("/")
    return "index" if not stripped else stripped.replace("/", "__")


def evaluate_diagram(metrics: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Return (failures, warnings) describing layout and readability defects."""
    failures: list[str] = []
    warnings: list[str] = []

    if not metrics.get("rendered") or metrics.get("syntaxError"):
        failures.append(
            f"Mermaid diagram #{metrics['idx']} failed to render or contains a syntax error."
        )
        return failures, warnings

    if metrics["svgW"] <= 0 or metrics["svgH"] <= 0:
        failures.append(f"Mermaid diagram #{metrics['idx']} has zero rendered dimensions.")
        return failures, warnings

    scale = metrics["scale"]
    eff_font = metrics["effectiveFontPx"]
    vb_w = metrics["vbW"]
    vb_h = metrics["vbH"]
    max_vb = max(vb_w, vb_h, 1)

    if scale < MIN_FAIL_SCALE or eff_font < MIN_FAIL_FONT_PX:
        failures.append(
            f"Diagram #{metrics['idx']} is scaled down too far for comfortable reading "
            f"(viewBox {vb_w}x{vb_h} into {metrics['hostW']}px column -> scale {scale}x, "
            f"effective text ~{eff_font}px < {MIN_FAIL_FONT_PX}px). "
            "Split independent groups into separate diagrams or reduce horizontal width."
        )
    elif scale < MIN_WARN_SCALE or eff_font < MIN_WARN_FONT_PX:
        warnings.append(
            f"Diagram #{metrics['idx']} text is slightly small "
            f"(scale {scale}x, effective text ~{eff_font}px); inspect the PNG carefully."
        )

    if metrics["clusterCount"] >= 2:
        quad_names = ("top-left", "top-right", "bottom-left", "bottom-right")
        empty_quads = [
            f"{name} ({cov:.0%})"
            for name, cov in zip(quad_names, metrics["quadCov"])
            if cov < MIN_QUADRANT_COV_MULTI_CLUSTER
        ]
        if empty_quads:
            failures.append(
                f"Diagram #{metrics['idx']} has severe whitespace imbalance across "
                f"{metrics['clusterCount']} subgraphs (nearly empty quadrant: "
                f"{', '.join(empty_quads)}; total coverage {metrics['totalCov']:.0%}). "
                "Separate loosely coupled sections into standalone diagrams."
            )
        elif metrics["totalCov"] < MIN_TOTAL_COV_MULTI_CLUSTER:
            failures.append(
                f"Diagram #{metrics['idx']} wastes too much canvas whitespace "
                f"(total coverage {metrics['totalCov']:.0%} < {MIN_TOTAL_COV_MULTI_CLUSTER:.0%})."
            )

    long_pipes = [
        e for e in metrics["longestEdges"]
        if (e["len"] / max_vb) > MAX_EDGE_SPAN_RATIO
        or (e["len"] > LONG_DETOUR_EDGE_PX and e["detour"] > MAX_DETOUR_RATIO)
    ]
    if long_pipes:
        worst = long_pipes[0]
        failures.append(
            f"Diagram #{metrics['idx']} has {len(long_pipes)} long routing pipe(s) "
            f"(longest {worst['len']}px, detour ratio {worst['detour']}x across {vb_w}x{vb_h} viewBox). "
            "Remove cross-section edges or split sections into separate diagrams."
        )

    if metrics["clippedNodes"]:
        labels = ", ".join(n["label"] for n in metrics["clippedNodes"][:3])
        failures.append(
            f"Diagram #{metrics['idx']} has text clipping outside node box(es): {labels}."
        )

    center_offset = metrics.get("centerOffsetPx", 0)
    if center_offset > MAX_CENTER_OFFSET_PX:
        failures.append(
            f"Diagram #{metrics['idx']} is not horizontally centered in its reading column "
            f"(center offset {center_offset}px > {MAX_CENTER_OFFSET_PX}px)."
        )

    aspect = metrics["aspectRatio"]
    if aspect > 2.4 or (0 < aspect < 0.4):
        warnings.append(
            f"Diagram #{metrics['idx']} has an extreme aspect ratio ({aspect}:1)."
        )

    return failures, warnings


def cmd_doctor(_args: argparse.Namespace) -> int:
    from playwright.sync_api import sync_playwright

    checks: dict[str, Any] = {
        "repo_root": str(ROOT),
        "uv": shutil.which("uv"),
        "zensical_toml": (ROOT / "zensical.toml").is_file(),
        "check_markdown_py": (ROOT / "scripts" / "check_markdown.py").is_file(),
        "stage_static_py": (ROOT / "scripts" / "stage_static.py").is_file(),
        "site_dir_exists": SITE_DIR.is_dir(),
        "required_outputs": {
            rel: (SITE_DIR / rel).is_file()
            for rel in (
                "index.html",
                "search.json",
                "CNAME",
                "roi-model/index.html",
                "scijava-common/scijava-common.html",
            )
        },
    }
    try:
        with sync_playwright() as p:
            browser, desc = launch_browser(p)
            browser.close()
        checks["browser"] = desc
        browser_ok = True
    except Exception as exc:
        checks["browser_error"] = str(exc)
        browser_ok = False

    ok = (
        bool(checks["uv"])
        and checks["zensical_toml"]
        and checks["check_markdown_py"]
        and checks["stage_static_py"]
        and checks["site_dir_exists"]
        and all(checks["required_outputs"].values())
        and browser_ok
    )
    checks["ready"] = ok
    print(json.dumps(checks, indent=2))
    return 0 if ok else 1


def cmd_build(_args: argparse.Namespace) -> int:
    steps = [
        ["uv", "run", "python", "scripts/check_markdown.py", "docs"],
        ["uvx", "zensical", "build", "--clean"],
        ["uv", "run", "python", "scripts/stage_static.py"],
    ]
    for cmd in steps:
        print(f"$ {' '.join(cmd)}", flush=True)
        res = subprocess.run(cmd, cwd=ROOT)
        if res.returncode != 0:
            print(f"FAILED ({res.returncode}): {' '.join(cmd)}", file=sys.stderr)
            return res.returncode
    return 0


def cmd_inspect(args: argparse.Namespace) -> int:
    from playwright.sync_api import sync_playwright

    if not SITE_DIR.is_dir():
        print("ERROR: site/ does not exist. Run 'build' first.", file=sys.stderr)
        return 1

    out_dir = Path(args.out).resolve() if args.out else default_evidence_dir()
    pages_dir = out_dir / "pages"
    diagrams_dir = out_dir / "diagrams"
    pages_dir.mkdir(parents=True, exist_ok=True)
    diagrams_dir.mkdir(parents=True, exist_ok=True)

    vw, vh = (int(x) for x in args.viewport.lower().split("x", 1))
    themes = [t.strip() for t in args.themes.split(",") if t.strip()]
    target_pages = [args.page] if args.page else discover_doc_pages(SITE_DIR)

    report: dict[str, Any] = {
        "evidence_dir": str(out_dir),
        "viewport": {"width": vw, "height": vh},
        "themes": themes,
        "pages": [],
        "failures": [],
        "warnings": [],
        "diagram_screenshots": [],
    }

    with serve_site(SITE_DIR) as base_url:
        with sync_playwright() as p:
            browser, browser_desc = launch_browser(p)
            report["browser"] = browser_desc
            try:
                for theme in themes:
                    context = browser.new_context(
                        viewport={"width": vw, "height": vh},
                        device_scale_factor=2,
                        color_scheme="dark" if theme == "dark" else "light",
                    )
                    context.add_init_script(SHADOW_HOOK_JS)
                    try:
                        for page_path in target_pages:
                            page = context.new_page()
                            raw_console_errors: list[str] = []
                            failed_requests: list[str] = []
                            ignored_github_release_404 = False
                            page.on(
                                "console",
                                lambda msg: raw_console_errors.append(msg.text)
                                if msg.type == "error"
                                else None,
                            )
                            page.on(
                                "pageerror",
                                lambda err: raw_console_errors.append(f"pageerror: {err}"),
                            )

                            def _on_response(resp: Any) -> None:
                                nonlocal ignored_github_release_404
                                if resp.status < 400:
                                    return
                                if (
                                    resp.status == 404
                                    and resp.url.startswith("https://api.github.com/repos/")
                                    and resp.url.endswith("/releases/latest")
                                ):
                                    ignored_github_release_404 = True
                                    return
                                failed_requests.append(f"{resp.status} {resp.url}")

                            page.on("response", _on_response)

                            url = base_url + page_path
                            resp = page.goto(url, wait_until="networkidle")
                            status = resp.status if resp else 0
                            if status != 200:
                                report["failures"].append(
                                    f"{page_path} ({theme}): HTTP {status}"
                                )

                            has_mermaid = page.locator("pre.mermaid, div.mermaid").count() > 0
                            if has_mermaid:
                                page.wait_for_function(
                                    """() => {
                                        const divs = [...document.querySelectorAll('div.mermaid')];
                                        return divs.length > 0 && divs.every(
                                            d => d.__verifyShadowRoot && d.__verifyShadowRoot.querySelector('svg')
                                        );
                                    }""",
                                    timeout=15000,
                                )

                            slug = slug_for_page(page_path)
                            full_png = pages_dir / f"{slug}-{theme}.png"
                            page.screenshot(path=str(full_png), full_page=True)

                            diagrams_metrics = (
                                page.evaluate(MERMAID_METRICS_JS) if has_mermaid else []
                            )
                            diagram_entries: list[dict[str, Any]] = []
                            mermaid_locators = page.locator("div.mermaid")

                            for d_metrics in diagrams_metrics:
                                idx = d_metrics["idx"]
                                diag_png = diagrams_dir / f"{slug}-diagram-{idx}-{theme}.png"
                                mermaid_locators.nth(idx).screenshot(path=str(diag_png))
                                report["diagram_screenshots"].append(str(diag_png))

                                d_fail, d_warn = evaluate_diagram(d_metrics)
                                for msg in d_fail:
                                    report["failures"].append(f"{page_path} ({theme}): {msg}")
                                for msg in d_warn:
                                    report["warnings"].append(f"{page_path} ({theme}): {msg}")

                                broken_svg_links: list[str] = []
                                for href in d_metrics.get("links", []):
                                    if href.startswith(("http://", "https://", "#", "mailto:")):
                                        continue
                                    check_url = urllib.request.urljoin(url, href)
                                    try:
                                        with urllib.request.urlopen(check_url, timeout=5) as r:
                                            if r.status != 200:
                                                broken_svg_links.append(f"{href} ({r.status})")
                                    except urllib.error.URLError as exc:
                                        broken_svg_links.append(f"{href} ({exc})")
                                if broken_svg_links:
                                    report["failures"].append(
                                        f"{page_path} ({theme}): broken Mermaid link(s): "
                                        + ", ".join(broken_svg_links)
                                    )

                                d_metrics["screenshot"] = str(diag_png)
                                d_metrics["failures"] = d_fail
                                d_metrics["warnings"] = d_warn
                                diagram_entries.append(d_metrics)

                            console_errors = [
                                err
                                for err in raw_console_errors
                                if not (
                                    ignored_github_release_404
                                    and not failed_requests
                                    and err == "Failed to load resource: the server responded with a status of 404 ()"
                                )
                            ]

                            if console_errors:
                                report["failures"].append(
                                    f"{page_path} ({theme}): console errors: {console_errors}"
                                )
                            if failed_requests:
                                report["failures"].append(
                                    f"{page_path} ({theme}): failed requests: {failed_requests}"
                                )

                            report["pages"].append(
                                {
                                    "path": page_path,
                                    "theme": theme,
                                    "status": status,
                                    "title": page.title(),
                                    "page_screenshot": str(full_png),
                                    "console_errors": console_errors,
                                    "failed_requests": failed_requests,
                                    "diagrams": diagram_entries,
                                }
                            )
                            page.close()
                    finally:
                        context.close()
            finally:
                browser.close()

    report_path = out_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Evidence directory: {out_dir}")
    print(f"Report: {report_path}")
    for shot in report["diagram_screenshots"]:
        print(f"Diagram PNG (open with read_file to visually inspect): {shot}")

    if report["warnings"]:
        print("\nWARNINGS:")
        for w in report["warnings"]:
            print(f"  - {w}")

    if report["failures"]:
        print("\nFAILURES:", file=sys.stderr)
        for f in report["failures"]:
            print(f"  - {f}", file=sys.stderr)
        return 1

    print(
        f"\nOK: Inspected {len(report['pages'])} page render(s) and "
        f"{len(report['diagram_screenshots'])} diagram screenshot(s) with zero automated failures."
    )
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    from playwright.sync_api import sync_playwright

    if not SITE_DIR.is_dir():
        print("ERROR: site/ does not exist. Run 'build' first.", file=sys.stderr)
        return 1

    out_dir = Path(args.out).resolve() if args.out else default_evidence_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    search_json = json.loads((SITE_DIR / "search.json").read_text(encoding="utf-8"))
    leaks = [
        item.get("location", "")
        for item in search_json.get("items", [])
        if any(
            item.get("location", "").startswith(prefix)
            for prefix in ("roi-model/", "scijava-common/", "roi-model#", "scijava-common#")
        )
        or item.get("location", "") in ("roi-model", "scijava-common")
    ]

    result: dict[str, Any] = {
        "evidence_dir": str(out_dir),
        "index_items": len(search_json.get("items", [])),
        "legacy_index_leaks": leaks,
    }
    failures: list[str] = []
    if leaks:
        failures.append(f"Legacy archives leaked into search.json: {leaks}")

    with serve_site(SITE_DIR) as base_url:
        with sync_playwright() as p:
            browser, browser_desc = launch_browser(p)
            result["browser"] = browser_desc
            try:
                page = browser.new_page(viewport={"width": 1280, "height": 900})
                page.goto(base_url + "/", wait_until="networkidle")
                page.get_by_role("button", name="Search").click()
                search_input = page.locator("input[aria-label='Search'], input[placeholder*='Search'], input[type='search'], input.md-search__input").first
                search_input.wait_for(state="visible", timeout=5000)

                search_input.fill(args.query)
                page.wait_for_timeout(400)
                match_png = out_dir / "search-match.png"
                page.screenshot(path=str(match_png))
                hit_count = page.locator(".md-search-result__item, [role='option'], .md-search-result a").count()
                result["query"] = args.query
                result["match_count"] = hit_count
                result["match_screenshot"] = str(match_png)
                if hit_count < 1:
                    failures.append(f"Search query {args.query!r} returned 0 UI results.")

                search_input.fill(args.empty_query)
                page.wait_for_timeout(400)
                empty_png = out_dir / "search-empty.png"
                page.screenshot(path=str(empty_png))
                empty_count = page.locator(".md-search-result__item, [role='option'], .md-search-result a").count()
                result["empty_query"] = args.empty_query
                result["empty_count"] = empty_count
                result["empty_screenshot"] = str(empty_png)
                if empty_count != 0:
                    failures.append(
                        f"Empty search query {args.empty_query!r} unexpectedly returned {empty_count} result(s)."
                    )
            finally:
                browser.close()

    result["failures"] = failures
    report_path = out_dir / "search-report.json"
    report_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 1 if failures else 0


def cmd_passthrough(args: argparse.Namespace) -> int:
    from playwright.sync_api import sync_playwright

    if not SITE_DIR.is_dir():
        print("ERROR: site/ does not exist. Run 'build' first.", file=sys.stderr)
        return 1

    out_dir = Path(args.out).resolve() if args.out else default_evidence_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    checks: dict[str, Any] = {"evidence_dir": str(out_dir), "endpoints": {}}

    cname_path = SITE_DIR / "CNAME"
    cname = cname_path.read_text(encoding="utf-8").strip() if cname_path.is_file() else ""
    checks["cname"] = cname
    if cname != "scijava.org":
        failures.append(f"Expected site/CNAME == 'scijava.org', got {cname!r}.")

    with serve_site(SITE_DIR) as base_url:
        for ep in (
            "/",
            "/search.json",
            "/assets/scijava-icon.png",
            "/roi-model/",
            "/scijava-common/scijava-common.html",
        ):
            try:
                with urllib.request.urlopen(base_url + ep, timeout=5) as r:
                    checks["endpoints"][ep] = {"status": r.status, "bytes": len(r.read())}
            except Exception as exc:
                checks["endpoints"][ep] = {"error": str(exc)}
                failures.append(f"Endpoint {ep} failed: {exc}")

        with sync_playwright() as p:
            browser, browser_desc = launch_browser(p)
            checks["browser"] = browser_desc
            try:
                context = browser.new_context(
                    viewport={"width": 1280, "height": 900}, color_scheme="light"
                )
                page = context.new_page()
                page.goto(base_url + "/", wait_until="networkidle")
                nav_text = page.locator("nav[aria-label='Navigation']").inner_text()
                checks["nav_items"] = [line.strip() for line in nav_text.splitlines() if line.strip()]
                for forbidden in ("roi-model", "scijava-common"):
                    if forbidden in nav_text.lower():
                        failures.append(f"Legacy archive {forbidden!r} leaked into sidebar nav.")

                initial_scheme = page.locator("body").get_attribute("data-md-color-scheme")
                toggled_schemes = [initial_scheme]
                for _ in range(3):
                    visible_label = page.locator("form[data-md-component='palette'] label:not([hidden])").first
                    if visible_label.count() == 0:
                        break
                    visible_label.click()
                    page.wait_for_timeout(150)
                    scheme = page.locator("body").get_attribute("data-md-color-scheme")
                    toggled_schemes.append(scheme)
                    if scheme == "slate":
                        break
                checks["palette_schemes_observed"] = toggled_schemes
                if "slate" not in toggled_schemes:
                    failures.append(f"Dark theme toggle never reached 'slate': {toggled_schemes}")

                dark_png = out_dir / "passthrough-dark-home.png"
                page.screenshot(path=str(dark_png))
                checks["dark_screenshot"] = str(dark_png)
                context.close()
            finally:
                browser.close()

    checks["failures"] = failures
    report_path = out_dir / "passthrough-report.json"
    report_path.write_text(json.dumps(checks, indent=2), encoding="utf-8")
    print(json.dumps(checks, indent=2))
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify scijava.org Zensical docs site and Mermaid diagram readability."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("doctor", help="Check toolchain, built site files, and headless browser availability.")
    sub.add_parser("build", help="Run check_markdown.py, zensical build --clean, and stage_static.py.")

    p_inspect = sub.add_parser("inspect", help="Render pages and audit Mermaid diagram readability.")
    p_inspect.add_argument("--page", help="Single URL path to inspect (default: all built doc pages).")
    p_inspect.add_argument("--themes", default="light,dark", help="Comma-separated themes: light,dark.")
    p_inspect.add_argument("--viewport", default="1280x900", help="Viewport WxH (default: 1280x900).")
    p_inspect.add_argument("--out", help="Evidence output directory (default: OS temp dir).")

    p_search = sub.add_parser("search", help="Exercise Zensical client-side search and index isolation.")
    p_search.add_argument("--query", default="SciJava", help="Query expected to return >= 1 result.")
    p_search.add_argument("--empty-query", default="zzznomatch999", help="Query expected to return 0 results.")
    p_search.add_argument("--out", help="Evidence output directory (default: OS temp dir).")

    p_pass = sub.add_parser("passthrough", help="Verify CNAME, legacy archive URLs, nav isolation, and theme toggle.")
    p_pass.add_argument("--out", help="Evidence output directory (default: OS temp dir).")

    args = parser.parse_args(argv)
    if args.command == "doctor":
        return cmd_doctor(args)
    if args.command == "build":
        return cmd_build(args)
    if args.command == "inspect":
        return cmd_inspect(args)
    if args.command == "search":
        return cmd_search(args)
    if args.command == "passthrough":
        return cmd_passthrough(args)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
