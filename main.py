import os
from pathlib import Path


ENTRY = "Packed for two nights. Parked by the door for a week. I’m not luggage. I’m your commitment issues on wheels."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
