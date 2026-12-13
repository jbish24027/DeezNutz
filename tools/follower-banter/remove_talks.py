"""Remove whole talks from a banter script by ID (user decisions). Usage: remove_talks.py <file> ID [ID ...]
A talk = its dashed rule line, the 'ID. TITLE' header, and everything up to the next talk's dashed rule or a ==== part rule."""
import re, sys
path, ids = sys.argv[1], set(sys.argv[2:])
lines = open(path, encoding="utf-8").read().split("\n")
out, i, removed = [], 0, []
HDR = re.compile(r"^([A-Z]{1,4}\d{1,4}[a-z]?)\.\s")
while i < len(lines):
    if lines[i].startswith("-" * 20) and i + 1 < len(lines) and (m := HDR.match(lines[i + 1])) and m.group(1) in ids:
        removed.append(m.group(1))
        j = i + 2
        while j < len(lines) and not (lines[j].startswith("-" * 20) and j + 1 < len(lines) and HDR.match(lines[j + 1])) \
                and not lines[j].startswith("=" * 20):
            j += 1
        i = j
        continue
    out.append(lines[i]); i += 1
open(path, "w", encoding="utf-8").write("\n".join(out))
print("removed", removed, "missing", sorted(ids - set(removed)))
