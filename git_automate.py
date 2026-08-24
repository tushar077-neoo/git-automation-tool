import subprocess

def run_git(*command):

    result = subprocess.run(
        ['git'] + list(command),
        capture_output=True,
        text=True,
        check=True
    )

    return result

def commit_and_push():

    try:
        status = run_git('status', '--porcelain')

        if status.stdout.strip():

            print("Changes Detected")
            print(status.stdout)

            message = input("Enter commit message: ").strip()

            if not message:
                print("Commit message cannot be empty")
                return

            run_git('add', '.')
            run_git('commit', '-m', message)
            run_git('push')

            print("Git operation successful!!")

        else:
            print("No changes detected!")

    except subprocess.CalledProcessError as error:

        print("Git Operation failed!!")
        print(error.stderr)

def check_status():
    result = run_git('status','--porcelain')

    if result.stdout.strip():
        print("Changes detected")
        print(result.stdout)

    else:
        print("No changes detected!")

def initialize_repository():

    try:
        run_git('rev-parse', '--is-inside-work-tree')
        print("Already initialized")

    except subprocess.CalledProcessError:

        print("Current folder is not a Git repository")
        print("Initializing...")

        try:
            run_git('init')
            print("Git repository initialized successfully")

        except subprocess.CalledProcessError as error:
            print("Initialization failed!")
            print(error.stderr)

def clone_repo():
    try:
        url = input("Enter repository URL :").strip()

        if not url:
            print("Enter a valid URL!")
            return

        path = input("Enter destination folder :").strip()

        if not path:
            print("Enter valid destination!")
            return
    
        run_git('clone',url,path)
        print("Cloned successfully")

    except subprocess.CalledProcessError as error:
                print("Cloning failed!")
                print(error.stderr)

def pull_changes():
    try:
        run_git('pull')
        print("Changes pulled successfully!")


    except subprocess.CalledProcessError as error:
        print("Pull failed")
        print(error.stderr)

def view_changes():
    try:
        result = run_git('diff')

        if result.stdout.strip():
            print(result.stdout)

        else:
            print("No Changes")

    except subprocess.CalledProcessError as error:
        print("Something went wrong!")
        print(error.stderr)

def commit_history():
    try:

        result = run_git('log',"--oneline")

        if result.stdout.strip():
            print("Commit history: ")
            print(result.stdout)

        else:
            print("No commit history found!")

    except subprocess.CalledProcessError as error:
        print("Opreation failed!")
        print(error.stderr)

def list_branches():
    try:
        result = run_git('branch')

        if result.stdout.strip():
            print("Branches: ")
            print(result.stdout)

        else:
            print("No branches found!")

    except subprocess.CalledProcessError as error:
        print("Branch opereation failed!")
        print(error.stderr)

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


def create_branch():

    name = input("Enter a name for branch: ").strip()

    if not name:
        print("Name can't be empty!")
        return
        
    try:
        run_git('switch','-c', name)
        print("Branch created Successfully")

    except subprocess.CalledProcessError as error:
        print("Operation Failed!")
        print(error.stderr)

def switch_branch():

    name = input("Enter a name for branch: ").strip()

    if not name:
        print("Branch name can't be empty")
        return

    try:
        run_git('switch', name)
        print("Switched successfully")\

    except subprocess.CalledProcessError as error:
        print("Operation Failed!")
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
        print("Operation Failed")
        print(error.stderr)