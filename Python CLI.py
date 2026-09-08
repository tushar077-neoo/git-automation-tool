from git_automate import git_manager
from file_operations import file_manager
from branch_manager import branch_manager


while True:

    print("\n================================")
    print("       GIT AUTOMATION TOOL")
    print("================================")
    print("1. Git Manager")
    print("2. Branch Manager")
    print("3. File Manager")
    print("0. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        git_manager()

    elif choice == "2":
        branch_manager()

    elif choice == "3":
        file_manager()

    elif choice == "0":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please select 0, 1, 2 or 3.")