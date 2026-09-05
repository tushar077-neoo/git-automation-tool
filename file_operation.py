from pathlib import Path 

def create_file():
    name = input("Enter file name: ").strip()

    if not name:
        print("File name cannot be empty! ")
        return

    path = Path(name)

    if path.exists():
        print("File already exist!")
        return

    path.touch()

    print("File created successfully!")

def delete_file():
    name = input("Enter file name you wish to delete").strip()

    if not name:
        print("File name cannot be empty!")
        return

    path = Path(name)

    if not path.exists():
        print("File does not exist!")
        return

    if not path.is_file():
        print("This is not a File!")
        return

    path.unlink()
    print("File deleted successfully!")

def create_folder():
    name = input("Enter folder name :").strip()

    if not name:
        print("Name cannot be empty!")
        return

    path = Path(name)

    if path.exists():
        print("File already exists!")
        return

    path.mkdir()
    print("Floder created successfully!")

def delete_folder():
    name = input("Enter folder name :").strip()

    if not name:
        print("Name cannot be empty!")
        return

    path = Path(name)
    if not path.exists():
        print("Folder does not exists")
        return

    path.rmdir()
    print("Folder deleted successfully!")