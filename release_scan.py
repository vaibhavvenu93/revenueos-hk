import re
from pathlib import Path

patterns = [
    r"AIza[0-9A-Za-z_-]{35}",
    r"sk-[A-Za-z0-9_-]{20,}",
    r"(?i)Bearer\s+[A-Za-z0-9_.-]{20,}",
    r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"
]

issues = []

for p in Path.cwd().rglob("*"):
    if not p.is_file():
        continue

    raw = p.read_bytes()

    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
        p.write_bytes(raw)

    content = raw.decode("utf-8")

    if any(re.search(x, content) for x in patterns):
        issues.append(str(p))

assert not issues, (
    "Potential sensitive content in: " + str(issues)
)

print("Release file scan: PASSED")
print("Manual content review still required.")
