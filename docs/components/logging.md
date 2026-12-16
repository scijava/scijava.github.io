---
title: Logging
description: How to log from SciJava code with LogService, set log levels, and route messages to SLF4J.
---

# Logging

If you are a Java developer, then it is very likely you *love* logging. At least, that's the conclusion new Java developers inevitably must draw, based on the fact that 97.3% of all Java libraries in the wild are logging frameworks. Given the jungle of logging complexity out there, it's easy to get confused about how logging works for any given project, and in fact how logging works in general across the Java software ecosystem. Fortunately, this friendly page is here to help you understand logging once and for all.

## What is logging?

Logging is a technique for reporting messages and/or events during program execution. It can be useful for many purposes: debugging, informing the user of things, keeping a permanent record of what transpired, etc.

For further reading, see Wikipedia's article on [Java logging frameworks](https://en.wikipedia.org/wiki/Java_logging_framework), and this nice article: [The State of Logging in Java](https://stackify.com/logging-java/) (May 2018).

## Why use a logging framework? What's wrong with `System.out.println`?

First of all, `System.out.println` is rather verbose. But more importantly, it is a bit inflexible: you cannot explicitly specify metadata such as the "severity" or "level" of the message, an associated exception stack trace, the source of the message, or other details. And you cannot customize the logging behavior based on context (e.g., log certain kinds of messages to a file, while others go to stdout).

For these reasons, nearly everyone and their dog either uses a logging framework, or invents their own. The [SciJava Common](scijava-common.md#application-context) project has opted to do both: the SciJava application framework provides a [`LogService`](https://github.com/scijava/scijava-common/blob/main/src/main/java/org/scijava/log/LogService.java) to abstract and encapsulate all logging. The default core implementation of this service is called [`StderrLogService`](https://github.com/scijava/scijava-common/blob/main/src/main/java/org/scijava/log/StderrLogService.java), and simply prints log messages to the standard output and error streams. This is done to avoid dependencies on any external logging frameworks or facades, as well as to offer a sufficiently rich logging API.

Like any service, an application can replace it, so code that logs does not need to know where its messages go:

```mermaid
---
config:
  markdownAutoWrap: false
  flowchart:
    nodeSpacing: 24
    rankSpacing: 36
    wrappingWidth: 320
    padding: 10
---
flowchart TD
    Code["Plugins and services"] -->|"log to"| Log["LogService"]
    Log -->|"by default"| Std["StderrLogService"]
    Log -->|"if installed"| S4J["SLF4JLogService"]
    Std -->|"prints to"| Con["stdout and stderr"]
    S4J -->|"forwards to"| Bind["SLF4J binding"]

    click S4J "https://github.com/scijava/scijava-log-slf4j" "scijava-log-slf4j on GitHub"
```

## Logging from your code

Declare a `LogService` parameter in any SciJava plugin:

```java
@Parameter
private LogService log;

@Override
public void run() {
  log.info("Starting analysis");
  log.debug("Detailed state");
}
```

## Log levels

| Level | What gets logged |
|---|---|
| `NONE` | Nothing |
| `ERROR` | Errors |
| `WARN` | Errors and warnings |
| `INFO` | Also informational messages (the default) |
| `DEBUG` | Also detailed debugging messages |
| `TRACE` | Everything |

Set the level with the `scijava.log.level` system property when launching Java:

```shell
java -Dscijava.log.level=debug ... org.example.MyMainClass
```

Or set it in code, before creating the application context:

```java
System.setProperty("scijava.log.level", "debug");
```

To change the level for one package and its subpackages, or for one class, append its name:

```shell
java -Dscijava.log.level:org.scijava.plugin=debug ... org.example.MyMainClass
```

If the `DEBUG` environment variable is set, the default level becomes `DEBUG`.

## Where messages go

The default implementation, `StderrLogService`, prints errors and warnings to standard error, and everything else to standard output.

A graphical application should also show these messages to the user, since the standard streams are otherwise invisible. Fiji does so with its [Console window](https://imagej.net/develop/logging).

## What about SLF4J?

The [SLF4J](https://www.slf4j.org/) project is a great idea: rather than yet another logging framework, it is a facade for logging frameworks. That is: it is an interface-driven API which can be backed by any logging framework you wish, via a dedicated *binding* library. In theory, if everyone just used SLF4J, they'd simply add a compile-time dependency on `org.slf4j:slf4j-api`, and ship the binding of their choice at runtime so that their application would then log using, say, [Apache Log4j](https://logging.apache.org/log4j/2.x/) or [java.util logging](https://docs.oracle.com/en/java/javase/21/docs/api/java.logging/java/util/logging/package-summary.html) or [Logback](https://logback.qos.ch/). Because every developer wants to decide that for themselves, right?

> **Note:** To be precise, the [Jakarta/Apache Commons Logging](https://commons.apache.org/proper/commons-logging/) project did the whole "facade" thing before SLF4J did. But the community seems to have largely standardized on SLF4J.

Unfortunately, SLF4J suffers from a few downsides:

- The API is very minimal. In particular, there is no way to set the log level at runtime in a framework-agnostic way.
- It complicates application deployment by requiring the inclusion of a logging binding [not explicitly declared in the project's dependency tree](https://www.slf4j.org/faq.html#maven2).
- By inventing a new standard for logging, there is [now one more competing standard](https://xkcd.com/927/).

Still, SLF4J is a nice thing, so the SciJava project does provide a [`LogService` implementation backed by SLF4J](https://github.com/scijava/scijava-log-slf4j), which zealous developers can use to redirect all SciJava logging to the SLF4J framework, which they can then [further redirect](https://en.wikipedia.org/wiki/Fundamental_theorem_of_software_engineering) using an SLF4J binding of their choosing!
