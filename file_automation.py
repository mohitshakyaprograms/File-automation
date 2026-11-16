
import os
import shutil


# File extensions and their destination folders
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
    """Get files directly inside the selected folder."""
    script_path = os.path.abspath(__file__)

    return [
        os.path.join(folder, name)
        for name in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, name))
        and os.path.abspath(os.path.join(folder, name)) != script_path
    ]


def organize_files(folder):
    files = get_files(folder)
    operations = []

    for file_path in files:
        filename = os.path.basename(file_path)
        category = get_category(filename)

        destination_folder = os.path.join(folder, category)
        destination = os.path.join(destination_folder, filename)
        destination = get_unique_path(destination)

        operations.append((file_path, destination, destination_folder))

    if not operations:
        print("\nNo files found to organize.")
        return

    print("\n--- ORGANIZATION PREVIEW ---")

    for source, destination, _ in operations:
        print(f"{os.path.basename(source)}  ->  {os.path.relpath(destination, folder)}")

    confirm = input("\nApply these changes? (y/n): ").strip().lower()

    if confirm != "y":
        print("Operation cancelled.")
        return

    moved = 0

    for source, destination, destination_folder in operations:
        try:
            os.makedirs(destination_folder, exist_ok=True)
            shutil.move(source, destination)
            moved += 1
        except OSError as error:
            print(f"Error moving {os.path.basename(source)}: {error}")

    print(f"\nSuccessfully organized {moved} file(s).")


def batch_rename(folder):
    files = sorted(get_files(folder))

    if not files:
        print("\nNo files found to rename.")
        return

    prefix = input("\nEnter the new filename prefix: ").strip()

    if not prefix or prefix in (".", "..") or any(
        char in prefix for char in '<>:"/\\|?*'
    ):
        print("Invalid prefix. Please use a valid filename.")
        return

    operations = []

    for index, source in enumerate(files, start=1):
        extension = os.path.splitext(source)[1]

        new_name = f"{prefix}_{index:03d}{extension}"
        destination = os.path.join(folder, new_name)
        destination = get_unique_path(destination)

        operations.append((source, destination))

    print("\n--- RENAME PREVIEW ---")

    for source, destination in operations:
        print(
            f"{os.path.basename(source)}  ->  "
            f"{os.path.basename(destination)}"
        )

    confirm = input("\nApply these changes? (y/n): ").strip().lower()

    if confirm != "y":
        print("Operation cancelled.")
        return

    renamed = 0

    for source, destination in operations:
        try:
            os.rename(source, destination)
            renamed += 1
        except OSError as error:
            print(f"Error renaming {os.path.basename(source)}: {error}")

    print(f"\nSuccessfully renamed {renamed} file(s).")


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
        organize_files(folder)

    elif choice == "2":
        batch_rename(folder)

    elif choice == "3":
        print("\nExiting program. Goodbye!")

    else:
        print("\nInvalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
  
