---
definition: Records the scope, method, findings and remediation of an accessibility evaluation.
created: 2026-12-01
updated: 2026-12-10
---

# Accessibility Audit - Terminal diagnostics

## Executive summary

### Definition

What was evaluated, what is the overall result, and which barriers matter most?

### Content

This review inspected the plain-text output of help, initialization and validation in a terminal without color. Success and failure were distinguishable by exit code and by text alone. The main open barrier is line length: a diagnostic of 195 characters must wrap or scroll at 80 columns. No conformance claim is made, because no assistive-technology user has tested the interface.

## Scope of review

### Definition

Which pages, states and user tasks were evaluated, and against which standard and conformance target?

### Content

The review covered three user tasks in the text interface: reading help, initializing documentation, and reading a failing and a passing validation result. It evaluated them against the project’s own requirement that every result is understandable from plain text, without color or icons. Screen-reader navigation, speech rendering of paths and diagrams, and Windows terminal behavior were out of scope and still need user testing.

## Review process

### Definition

Who evaluated it, when, in what environment, and with which methods and tools?

### Content

The kit maintainer performed the review on 1 December 2026 by inspection, without assistive-technology users. Revision 3443810 ran on Linux with Python 3.14.4 in a disposable Git repository, with `TERM=dumb`, `NO_COLOR=1` and `COLUMNS=80`. The review captured stdout, stderr and exit codes for help, initialization and validation. In the seeded Domain Glossary it changed the H2 `Vocabulary` to `Words`, checked, then restored it.

## Results and recommended actions

### Definition

What barriers were observed, who was affected, how severe were they, and what action is recommended?

### Content

| Finding | Impact | Priority | Recommended action |
| --- | --- | --- | --- |
| Help, initialization and a successful check emitted usable plain text with exit code 0. The failing check returned 1 and printed text on stderr without ANSI escapes. | A user can capture the result in a file or distinguish failure in a script without seeing color or an icon. | Keep | Preserve this behavior and repeat the capture in later reviews. |
| The failure named the file, the missing heading and the unexpected replacement on two separate lines. The longest line was 195 characters with an 80-column setting. | The correction survives redirection. A narrow terminal must wrap or scroll for the full file and remedy. The effect on speech navigation is unknown. | Investigate | Test with terminal and screen-reader users before changing the output format. |

## Remediation and retest

### Definition

Who owns each correction, and how will it be verified?

### Content

Restoring the original heading returned the check to exit code 0. Repeat the same edit after a diagnostic format change. Verify the path and remedy remain readable in plain text and record any change in wrapping. A follow-up with assistive-technology users is needed before making an accessibility conformance claim. [Command contract](<../../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md>)
