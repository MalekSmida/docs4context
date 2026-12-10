---
definition: Documents accessibility audit for designers reviewing accessibility evidence.
created: 2026-12-01
updated: 2026-12-01
---

# Accessibility Audit - Terminal diagnostics

## Scope and method

### Definition

Which user tasks were assessed, in what environment, and by what method?

### Content

On 1 December 2026, exercised revision 3443810 on Linux with Python 3.14.4 in a disposable Git repository. Set `TERM=dumb`, `NO_COLOR=1` and `COLUMNS=80`, captured stdout, stderr and exit codes, and ran help, initialization and validation. In the seeded Domain Glossary changed the H2 `Vocabulary` to `Words`, checked, then restored it. This is an inspection of the text interface. Screen-reader navigation, speech rendering of paths and diagrams, and Windows terminal behavior still need user testing.

## Findings

### Definition

What barriers were observed, who was affected, and how severe were they?

### Content

| Finding | Impact | Priority |
| --- | --- | --- |
| Help, initialization and a successful check emitted usable plain text with exit code 0. The failing check returned 1 and printed text on stderr without ANSI escapes. | A user can capture the result in a file or distinguish failure in a script without seeing color or an icon. | Preserve in later reviews. |
| The failure named the file, the missing heading and the unexpected replacement on two separate lines. The longest line was 195 characters with an 80-column setting. | The correction survives redirection. A narrow terminal must wrap or scroll for the full file and remedy. The effect on speech navigation is unknown. | Investigate with terminal and screen-reader users before changing the output format. |

## Remediation and retest

### Definition

Who owns each correction, and how will it be verified?

### Content

Restoring the original heading returned the check to exit code 0. Repeat the same edit after a diagnostic format change. Verify the path and remedy remain readable in plain text and record any change in wrapping. A follow-up with assistive-technology users is needed before making an accessibility conformance claim. [Command contract](<../../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md>)
