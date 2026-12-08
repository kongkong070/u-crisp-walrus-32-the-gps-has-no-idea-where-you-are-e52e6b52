#!/usr/bin/env python3
"""GPS one-liner entry: writes a single spoken navigation line."""

import os
from pathlib import Path

LINE = (
    "Continue straight for twelve minutes. "
    "I don't know where we are, but stopping would make it official."
)


def output_dir() -> Path:
    candidate = Path("/output")
    if candidate.is_dir() and os.access(candidate, os.W_OK):
        return candidate
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def clear_children(directory: Path) -> None:
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return cleaned


def main() -> None:
    line = validate(LINE)
    directory = output_dir()
    clear_children(directory)
    (directory / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
