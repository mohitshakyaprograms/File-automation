"""Sort the files in a folder into subfolders by file type."""

import os
import shutil

from .common import get_category, get_files, get_unique_path


class FileOrganizer:
    """Organizes one folder: plans the moves, shows a preview, then applies them."""

    def __init__(self, folder):
        self.folder = os.path.abspath(folder)

    def plan(self):
        """Work out every move without changing anything yet."""
        operations = []

        for file_path in get_files(self.folder):
            filename = os.path.basename(file_path)
            category = get_category(filename)

            destination_folder = os.path.join(self.folder, category)
            destination = os.path.join(destination_folder, filename)
            destination = get_unique_path(destination)

            operations.append((file_path, destination, destination_folder))

        return operations

    def organize(self):
        operations = self.plan()

        if not operations:
            print("\nNo files found to organize.")
            return 0

        print("\n--- ORGANIZATION PREVIEW ---")

        for source, destination, _ in operations:
            print(f"{os.path.basename(source)}  ->  {os.path.relpath(destination, self.folder)}")

        confirm = input("\nApply these changes? (y/n): ").strip().lower()

        if confirm != "y":
            print("Operation cancelled.")
            return 0

        moved = 0

        for source, destination, destination_folder in operations:
            try:
                os.makedirs(destination_folder, exist_ok=True)
                shutil.move(source, destination)
                moved += 1
            except OSError as error:
                print(f"Error moving {os.path.basename(source)}: {error}")

        print(f"\nSuccessfully organized {moved} file(s).")
        return moved
