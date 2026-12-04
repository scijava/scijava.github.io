---
title: ImageJ Update Sites and Registry
description: How sites.imagej.net storage and WebDAV uploads work, list-of-update-sites PR governance, and the next-gen Fiji Updater.
---

# ImageJ update sites and registry

ImageJ and Fiji distribute plugins through plain HTTPS file stores paired with a separate curated registry in [imagej/list-of-update-sites](https://github.com/imagej/list-of-update-sites). Community plugin upload walkthroughs live on [imagej.net/update-sites](https://imagej.net/update-sites/); this page covers maintainer architecture and governance.

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 34
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Maint["Plugin maintainer"] -->|"WebDAV / SSH upload"| Sites["sites.imagej.net (db.xml.gz + JARs)"]
    PR["Contributor PR (sites.yml)"] -->|"CI + gh-pages deploy"| Catalog["list-of-update-sites (sites.xml)"]
    Sites -->|"HTTPS downloads"| Fiji["Fiji Updater"]
    Catalog -->|"Manage Update Sites list"| Fiji
```

## Storage format (`sites.imagej.net`)

- **Manifest (`db.xml.gz`):** Gzipped XML listing `<pluginRecords>` with `<plugin>` entries tracking *any* file relative to the Fiji root (not only JARs).
- **Timestamped immutable files:** Uploaded files are stored as `<filename>-<YYYYMMDDHHMMSS>` (timestamp appended after `.jar`). Superseded files remain on disk and in `db.xml.gz` as `<previous-version>` entries (`timestamp-obsolete` was added around 2020 to disambiguate reinstated files).
- **Stats directories:** Aggregated `stats/` directories are generated periodically from web logs with counts only (no IP addresses) and are unrelated to Updater metadata.
- **Version-suffix gotcha:** Maven version parsing was added onto originally unversioned filenames via regex heuristics, which can still misparse parts of an `artifactId` as a version suffix.

## Uploads and operational gotchas

- **Protocols:** Downloads use plain HTTPS. Uploads use Apache `mod_dav` (WebDAV, configured as `webdav:<username>` in **Help > Update...**, **Advanced Mode**) or SSH/SFTP, or headless CLI via `fiji --update upload-complete-site <site>`.
- **WebDAV 10-minute lock gotcha:** Uploading locks `db.xml.gz` via WebDAV. If Fiji crashes mid-upload, the lock persists until server-side expiry (roughly 10 minutes). Wait for expiry rather than trying to clear locks manually.
- **No blind CI auto-uploads:** Automatically uploading from `main` in CI historically broke update sites (including `Fiji`) and was reverted to controlled releases.
- **Hosting versus catalog separation:** Space on `sites.imagej.net` is requested on the [Image.sc Forum](https://forum.image.sc/) and provisioned manually by maintainers. Because the Fiji Updater reads its catalog from `imagej/list-of-update-sites` rather than directory listings, private hosted sites and third-party mirrors work cleanly. Server inventories, configurations, and credentials stay private.

## `imagej/list-of-update-sites` governance and CI

The public update site list is maintained in [imagej/list-of-update-sites](https://github.com/imagej/list-of-update-sites) inside `sites.yml` (fields: `name`, `id`, `url`, `description`, `maintainers`).

- **PR validation (`check-pr.yml` -> `.github/build.sh`):**
    1. `yamllint` checking YAML syntax and forbidding duplicate keys.
    2. Duplicate `id:` check across all site entries.
    3. Case-insensitive alphabetical sort check on community sites.
    4. `generate-legacy-pages.py` rendering and XML-validating `sites.xml`, `sites_insecure.xml`, and `sites.html`.
    5. `cram tests` (`tests/updater-urls.t`) verifying live V1 Updater redirects and `imagej.net/api.php` XML responses.
- **Deployment (`deploy.yml`):** Pushes `index.html`, `sites.yml`, `sites.xml`, and `sites_insecure.xml` to `gh-pages` on merges to `main`.
- **Trusted-editor collaborator model:** New contributors submit a pull request for their first change. Once a maintainer reviews and merges a legitimate PR, they invite the author as an **Outside Collaborator** with write access scoped strictly to `imagej/list-of-update-sites` (never the `imagej` organization).

## Legacy updater modules

The current production updater spans four repositories: `imagej/imagej-updater` (headless core and CLI), `imagej/imagej-ui-swing` (Swing GUI and **Help > Update...** command), `imagej/imagej-plugins-uploader-webdav`, and `imagej/imagej-plugins-uploader-ssh`.

## Next-generation Fiji Updater (in progress)

> **Active work:** A consolidated multi-module Java 11 JPMS rewrite under `sc.fiji.updater` (`fiji/fiji-updater`) is under development and has not yet replaced the legacy updater in production.

- **Primary goal (multi-channel update sites):** Organizes editions by letter code (`A`, `B`, `C`, ...) under `sites.imagej.net/<site>/<channel>/db.xml.gz`, separating in-channel **Update** from cross-channel **Upgrade**. Fiji Stable (Java 8) will not be retrofitted; channels start clean at Channel `A`.
- **Secondary goal (Maven-native update sites):** Adds `<component>` entries declaring Maven coordinates (`groupId:artifactId`) so the updater resolves JARs directly from Maven repositories instead of tracking individual files. Keep detailed design docs in `fiji/fiji-updater` until shipped.
