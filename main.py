from git_automate import commit_and_push, check_status

while True:

    print("1. Commit and Push")
    print("2. Status")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        commit_and_push()

    elif choice == "2":
        check_status()

    elif choice == "0":
        break