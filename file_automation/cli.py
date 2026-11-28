"""Command-line menu for the file automation tool."""

import os

from .organizer import FileOrganizer
from .renamer import BatchRenamer


def main():
    print("=" * 45)
    print("       PYTHON FILE AUTOMATION TOOL")
    print("=" * 45)

    folder = input("\nEnter the folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("\nError: Invalid folder path.")
        return

    folder = os.path.abspath(folder)

    print("\nChoose an operation:")
    print("1. Organize files into folders")
    print("2. Batch rename files")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":
        FileOrganizer(folder).organize()
    elif choice == "2":
        BatchRenamer(folder).rename()
    elif choice == "3":
        print("\nExiting program. Goodbye!")
    else:
        print("\nInvalid choice. Please select 1, 2, or 3.")
