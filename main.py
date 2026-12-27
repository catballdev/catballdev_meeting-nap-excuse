"""Entrypoint for emitting the meeting-nap excuse entry to entry.txt."""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Read line.txt next to this script and copy it verbatim to entry.txt."""
    # Resolve relative to main.py so execution from any working directory works.
    line_path = Path(__file__).resolve().parent / "line.txt"
    text = line_path.read_text(encoding="utf-8")

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Write verbatim UTF-8 content and enforce 0644 permissions regardless of umask.
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
