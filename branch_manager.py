import subprocess
from git_automate import run_git

def branch_manager():

    while True:

        print("\n================================")
        print("         BRANCH MANAGER")
        print("================================")
        print("1. List Branches")
        print("2. Create Branch")
        print("3. Switch Branch")
        print("4. Delete Branch")
        print("0. Back")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            list_branches()

        elif choice == "2":
            create_branch()

        elif choice == "3":
            switch_branch()

        elif choice == "4":
            delete_branch()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


def list_branches():
    try:
        result = run_git('branch')

        if result.stdout.strip():
            print("Branches: ")
            print(result.stdout)

        else:
            print("No branches found!")

    except subprocess.CalledProcessError as error:
        print("Branch operation failed!")
        print(error.stderr)

def create_branch():

    name = input("Enter a name for branch: ").strip()

    if not name:
        print("Name can't be empty!")
        return
        
    try:
        run_git('switch','-c', name)
        print("Branch created successfully")

    except subprocess.CalledProcessError as error:
        print("Operation failed!")
        print(error.stderr)

def switch_branch():

    name = input("Enter a name for branch: ").strip()

    if not name:
        print("Branch name can't be empty")
        return

    try:
        run_git('switch', name)
        print("Switched successfully")

    except subprocess.CalledProcessError as error:
        print("Operation failed!")
        print(error.stderr)

def delete_branch():

    name = input("Enter name of the branch: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        run_git('branch','-d', name)
        print("Branch deleted!!")

    except subprocess.CalledProcessError as error:
        print("Operation failed")
        print(error.stderr)