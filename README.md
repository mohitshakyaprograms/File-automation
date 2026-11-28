# File-automation

Python script that automates file organization and batch renaming using `os` and `shutil`.

## What it does

- Sorts files in a folder into subfolders by type (Images, Documents, Videos, Audio, Archives, Code, Others)
- Renames multiple files in one go (`photo_001.jpg`, `photo_002.jpg`, ...)
- Shows a preview of every change and asks before applying it, so nothing moves without your say-so
- Never overwrites a file: if a name already exists in the destination, it adds `_1`, `_2`, and so on

### Before / after

Before:

```
Downloads/
  photo.jpg  report.pdf  song.mp3  notes.txt
```

After organizing:

```
Downloads/
  Images/photo.jpg  Documents/report.pdf  Documents/notes.txt  Audio/song.mp3
```

## How it is organized

The code is split into 3 reusable modules, with a small class for each job:

- `file_automation/common.py` — file-type categories and shared helpers
- `file_automation/organizer.py` — `FileOrganizer`, sorts files into folders
- `file_automation/renamer.py` — `BatchRenamer`, renames files with a prefix
- `file_automation/cli.py` — the menu that ties them together

## Built with

Python 3 (standard library only: `os`, `shutil`). No packages to install.

## How to run

1. Install Python 3
2. Run: `python main.py` (or the old command, `python file_automation.py`, still works)
3. Enter the folder path when asked, then choose 1 to organize or 2 to rename

## What it does NOT do

- It never deletes files.
- It only looks at files directly inside the folder you give it, not subfolders.
- It never moves the script itself.
- Unknown file types go into an `Others` folder instead of being left behind.
