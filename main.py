import os
from pathlib import Path


OPENING = "Packed for two nights. Parked by the door for a week. "
PUNCHLINE = "I’m not luggage. I’m your commitment issues on wheels."
ENTRY = OPENING + PUNCHLINE

def main():
    """Write the make.fun entry to the configured output directory."""
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    entry_path = output_directory / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
