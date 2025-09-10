from pathlib import Path
from typing import List


def read_text_file(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def list_files(directory: Path, extensions: List[str]) -> List[Path]:
    if not directory.exists():
        return []
    exts = {e.lower().lstrip(".") for e in extensions}
    return [p for p in directory.rglob("*") if p.is_file() and p.suffix.lower().lstrip(".") in exts] 