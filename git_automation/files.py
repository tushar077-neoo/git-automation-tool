from pathlib import Path

def file_manager():

    while True:

        print("\n================================")
        print("         FILE MANAGER")
        print("================================")
        print("1. Create File")
        print("2. Delete File")
        print("3. Create Folder")
        print("4. Delete Folder")
        print("5. List Directory")
        print("0. Back")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_file()

        elif choice == "2":
            delete_file()

        elif choice == "3":
            create_folder()

        elif choice == "4":
            delete_folder()

        elif choice == "5":
            list_dir()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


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


def list_dir():
    name = input("Enter directory name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    path = Path(name)

    if not path.exists():
        print("Path does not exist!")
        return

    if not path.is_dir():
        print("Directory not found!")
        return

    for item in path.iterdir():
        if item.is_dir():
            print("[Folder]", item.name)

        elif item.is_file():
            print("[File]", item.name)

    
