import os
from pathlib import Path

ENTRY = "Sorry I missed the 9am call: my toddler hid my phone in the laundry basket and I found it mid-spin cycle."

# Gate: one line, 1-120 characters, not only whitespace.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 120 and ENTRY.strip()

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
