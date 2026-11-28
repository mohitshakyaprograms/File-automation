"""Shared helpers for the file automation tool.

This module holds the small functions both the organizer and the
renamer need: which folder a file belongs in, how to avoid overwriting
an existing file, and how to list the files in a folder.
"""

import os
import sys


# File extensions and their destination folders.
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".webm"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js", ".sql", ".json"],
}


def get_category(filename):
    extension = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(path):
    """Generate a destination path without overwriting existing files."""
    if not os.path.exists(path):
        return path

    folder = os.path.dirname(path)
    name, extension = os.path.splitext(os.path.basename(path))
    counter = 1

    while True:
        new_name = f"{name}_{counter}{extension}"
        new_path = os.path.join(folder, new_name)

        if not os.path.exists(new_path):
            return new_path

        counter += 1


def get_files(folder):
    """Get files directly inside the selected folder.

    The script used to launch the tool is left out, so organizing a
    folder never moves the tool itself.
    """
    script_path = os.path.abspath(sys.argv[0])

    return [
        os.path.join(folder, name)
        for name in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, name))
        and os.path.abspath(os.path.join(folder, name)) != script_path
    ]
