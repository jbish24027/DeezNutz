---
name: bash-tool-double-backslash-collapse
description: "The Bash tool on this machine collapses every `\\\\` to `\\` before the shell sees it — even inside <<'EOF' heredocs — so Python string literals with escaped backslashes silently turn into control characters"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: d0f3d0d2-513f-45ab-bcee-7e2f41994147
  modified: 2026-08-21T12:20:56.780Z
---

In this environment the Bash tool rewrites `\\` → `\` (pairwise: `\\\\` → `\\`) before bash runs, and a quoted heredoc does NOT protect against it. A Python literal like `"1\\fileid"` arrives as `"1\fileid"` — a form feed — and `"\\0\\b"` becomes NUL + backspace. Single-backslash escapes (`\r\n`, `\xef`) are unaffected, which is why it hides until a file needs a literal backslash.

Proven 2026-08-21: a hand-written MO2 meta.ini and download .meta were silently corrupted (control bytes 12, 0, 8); the only visible symptom was a Python `SyntaxWarning: invalid escape sequence` — treat that warning as a corruption alarm, never as noise.

**Why:** MO2 meta files, Windows paths in ledgers, and `@Variant(\0...)` blobs all need literal backslashes; a corrupted meta.ini makes MO2 lose the Nexus link for the mod.

**How to apply:** Build literal backslashes in Python with `chr(92)` (or write the file with the Write tool, which is verbatim), then re-read the file and assert no bytes < 32 other than tab/CR/LF. Sister trap: [[powershell-brackets-glob-trap]].

## 2026-08-30 - it also silently corrupts C++ SOURCE written via a heredoc

Writing a .cpp through a quoted bash heredoc collapsed a doubled backslash in a string literal, so
"Data\\SKSE\\Plugins\\X.ini" became "Data\SKSE\Plugins\X.ini". MSVC does not error on
\S / \P / \R - it drops the backslash and compiles "DataSKSEPluginsX.ini". The plugin then found
no ini, parsed 0 rules, never installed its hook, and did NOTHING in game with no error anywhere.
Cost a whole build + install + play cycle.

**How to apply:** in any generated source, use FORWARD slashes in Windows paths - they work in
every Win32 API and in std::ifstream, and they cannot be corrupted this way. When a backslash is
truly required, write the file with the Write/Edit tool, never a heredoc, and then grep the
COMPILED BINARY for the expected literal before shipping it ().
Also: log loudly when a config file fails to open - a silent early return is what hid this.

**2026-09-06 again:** a Python `b"\\2026"` literal inside a heredoc reached Python as `\2026` (octal escape 0x82 + "6"), and a `.replace()` meant to repair it was a silent no-op for the same reason. Escape a literal backslash as `\x5c` in any Python/regex text sent through the Bash tool, or build it with chr(92); printf in the shell collapses it too. Verify written files with a non-ASCII byte scan afterwards.

**Second trap (2026-09-25): `(tasklist | grep -qi modorganizer && exit 1); python ...` does NOT abort - `exit`
inside a `( ... )` subshell only ends the subshell, and the write after the semicolon still runs (it wrote a mod
ini while MO2 was open). Guard writes with `if tasklist | grep -qi 'modorganizer\|skyrimse'; then echo RUNNING;
else <write>; fi`, or do the check inside the Python that writes (place.py / install_batch2.py do it right).

**09-26 addition:** a python heredoc whose body contained r''' (triple SINGLE quotes) died in bash with "unexpected EOF while looking for matching quote" before python ran - the tool's own quoting breaks on it. Write long scripts with the Write tool and run `python file.py`; keep heredoc bodies to double quotes.

**2026-10-24 bite:** two MO2 executables written into `ModOrganizer.ini` [customExecutables] with `workingDirectory=C:\1. AUTHORIA\...` came out single-backslashed through the Bash tool; Qt read `` as an escape, the entries parsed as garbage and MO2 dropped both on its next save (user saw no AutoBlend in the dropdown). Fix: write MO2 ini paths with FORWARD slashes (`C:/1. AUTHORIA/_tools/AutoBlend`), exactly as MO2 writes FasterNGIO (entry 24). Backup `ModOrganizer.ini.bak-exefix-20261024`.
