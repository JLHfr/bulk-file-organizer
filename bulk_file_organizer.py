#!/usr/bin/env python3
"""
bulk_file_organizer.py

Automatically organizes files in a folder by type (and optionally by date),
including a safe "dry run" preview mode. Built as a freelance portfolio demo:
shows filesystem automation, CLI design, and safe defaults (dry-run first).

Usage:
    python bulk_file_organizer.py --path ~/Downloads --dry-run
    python bulk_file_organizer.py --path ~/Downloads --by-date
    python bulk_file_organizer.py --path ~/Downloads
"""

import argparse
import shutil
from datetime import datetime
from pathlib import Path

CATEGORY_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".flac", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".sh"],
}


def categorize(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    for category, extensions in CATEGORY_MAP.items():
        if ext in extensions:
            return category
    return "Other"


def organize(folder: Path, by_date: bool, dry_run: bool) -> None:
    if not folder.is_dir():
        print(f"Error: {folder} is not a valid directory.")
        return

    moved_count = 0
    for item in folder.iterdir():
        if item.is_dir():
            continue  # skip existing folders

        category = categorize(item)
        dest_folder = folder / category

        if by_date:
            mod_time = datetime.fromtimestamp(item.stat().st_mtime)
            dest_folder = dest_folder / mod_time.strftime("%Y-%m")

        dest_path = dest_folder / item.name

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name} -> {dest_folder}/")
        else:
            dest_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {dest_folder}/")

        moved_count += 1

    action = "Would organize" if dry_run else "Organized"
    print(f"\n{action} {moved_count} file(s) in {folder}")


def main():
    parser = argparse.ArgumentParser(description="Organize files in a folder by type (and optionally by date).")
    parser.add_argument("--path", required=True, help="Folder to organize")
    parser.add_argument("--by-date", action="store_true", help="Also group into year-month subfolders")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    args = parser.parse_args()

    organize(Path(args.path).expanduser(), args.by_date, args.dry_run)


if __name__ == "__main__":
    main()
