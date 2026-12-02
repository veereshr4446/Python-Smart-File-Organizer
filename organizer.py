"""Smart File Organizer - sorts files in a folder into category subfolders.

Usage:
    python organizer.py <folder>             # preview only (dry run)
    python organizer.py <folder> --apply     # actually move files
"""
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".md"},
    "Music": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".c", ".cpp", ".java", ".html", ".css"},
}


def category_for(path: Path) -> str:
    """Return the category name for a file based on its extension."""
    ext = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return "Others"


def unique_destination(dest: Path) -> Path:
    """If dest exists, return 'name (1).ext', 'name (2).ext', ... so nothing is overwritten."""
    if not dest.exists():
        return dest
    counter = 1
    while True:
        candidate = dest.with_name(f"{dest.stem} ({counter}){dest.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder: Path, apply: bool = False) -> list[tuple[Path, Path]]:
    """Plan (and optionally perform) the moves. Returns a list of (source, destination)."""
    moves = []
    for item in sorted(folder.iterdir()):
        if not item.is_file():  # skip subfolders (including our category folders)
            continue
        dest = unique_destination(folder / category_for(item) / item.name)
        moves.append((item, dest))
        if apply:
            dest.parent.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest))
    return moves


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("folder", type=Path, help="folder to organize")
    parser.add_argument("--apply", action="store_true", help="move files (default is preview only)")
    args = parser.parse_args()

    if not args.folder.is_dir():
        parser.error(f"'{args.folder}' is not a folder")

    moves = organize(args.folder, apply=args.apply)
    verb = "Moved" if args.apply else "Would move"
    for src, dest in moves:
        print(f"{verb}: {src.name}  ->  {dest.parent.name}/{dest.name}")
    print(f"\n{len(moves)} file(s) {'moved' if args.apply else 'previewed (use --apply to move)'}.")


if __name__ == "__main__":
    main()
