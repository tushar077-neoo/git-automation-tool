from pathlib import Path


def create_file():
    name = input("Enter file name: ").strip()

    if not name:
        print("File name cannot be empty!")
        return

    path = Path(name)

    if path.exists():
        print("File already exists!")
        return

    path.touch()

    print("File created successfully!")


def delete_file():
    name = input("Enter file name you wish to delete: ").strip()

    if not name:
        print("File name cannot be empty!")
        return

    path = Path(name)

    if not path.exists():
        print("File does not exist!")
        return

    if not path.is_file():
        print("This is not a file!")
        return

    path.unlink()

    print("File deleted successfully!")


def create_folder():
    name = input("Enter folder name: ").strip()

    if not name:
        print("Folder name cannot be empty!")
        return

    path = Path(name)

    if path.exists():
        print("Folder already exists!")
        return

    path.mkdir()

    print("Folder created successfully!")


def delete_folder():
    name = input("Enter folder name: ").strip()

    if not name:
        print("Folder name cannot be empty!")
        return

    path = Path(name)

    if not path.exists():
        print("Folder does not exist!")
        return

    if not path.is_dir():
        print("This is not a folder!")
        return

    path.rmdir()

    print("Folder deleted successfully!")