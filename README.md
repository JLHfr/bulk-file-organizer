# Bulk File Organizer

A Python automation script that sorts files into folders by type — and optionally by month — with a safe dry-run preview mode so you can check what will happen before anything moves.

## Use cases
- Cleaning up a cluttered Downloads or Documents folder
- Organizing bulk file exports (e.g. from a data pipeline or camera dump)
- Automating recurring file sorting as part of a larger workflow

## Installation

```bash
git clone https://github.com/JLHfr/bulk-file-organizer.git
cd bulk-file-organizer
```

No external dependencies — uses only the Python standard library.

## Usage

```bash
# Preview what would happen (recommended first run)
python bulk_file_organizer.py --path ~/Downloads --dry-run

# Actually organize files by type
python bulk_file_organizer.py --path ~/Downloads

# Organize by type AND group into year-month subfolders
python bulk_file_organizer.py --path ~/Downloads --by-date
```

## Arguments

| Argument | Required | Description |
|---|---|---|
| `--path` | Yes | Folder to organize |
| `--by-date` | No | Also group files into `YYYY-MM` subfolders |
| `--dry-run` | No | Preview changes without moving any files |

## Categories
Files are sorted into: `Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Code`, and `Other` (catch-all for unmatched extensions). Category rules are easily customizable in the script.

## Safety
Always run with `--dry-run` first on a folder you care about. The script only processes files at the top level of the given path — it does not touch existing subfolders.

## License
MIT — free to use and modify.

## Available for freelance work
I build custom automation scripts tailored to your specific workflow. Reach out on Upwork or open an issue here to discuss a project.
