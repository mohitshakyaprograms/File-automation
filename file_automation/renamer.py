"""Rename every file in a folder to <prefix>_001, <prefix>_002, ..."""

import os

from .common import get_files, get_unique_path


class BatchRenamer:
    """Renames the files in one folder: plans the renames, shows a preview, then applies them."""

    def __init__(self, folder):
        self.folder = os.path.abspath(folder)

    def plan(self, prefix):
        """Work out every rename without changing anything yet."""
        operations = []

        for index, source in enumerate(sorted(get_files(self.folder)), start=1):
            extension = os.path.splitext(source)[1]

            new_name = f"{prefix}_{index:03d}{extension}"
            destination = os.path.join(self.folder, new_name)
            destination = get_unique_path(destination)

            operations.append((source, destination))

        return operations

    def rename(self):
        files = sorted(get_files(self.folder))

        if not files:
            print("\nNo files found to rename.")
            return 0

        prefix = input("\nEnter the new filename prefix: ").strip()

        if not prefix or prefix in (".", "..") or any(
            char in prefix for char in '<>:"/\\|?*'
        ):
            print("Invalid prefix. Please use a valid filename.")
            return 0

        operations = self.plan(prefix)

        print("\n--- RENAME PREVIEW ---")

        for source, destination in operations:
            print(
                f"{os.path.basename(source)}  ->  "
                f"{os.path.basename(destination)}"
            )

        confirm = input("\nApply these changes? (y/n): ").strip().lower()

        if confirm != "y":
            print("Operation cancelled.")
            return 0

        renamed = 0

        for source, destination in operations:
            try:
                os.rename(source, destination)
                renamed += 1
            except OSError as error:
                print(f"Error renaming {os.path.basename(source)}: {error}")

        print(f"\nSuccessfully renamed {renamed} file(s).")
        return renamed
