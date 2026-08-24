from git_automate import commit_and_push, check_status, initialize_repository, clone_repo, pull_changes, view_changes, commit_history, branch_manager

while True:

    print("\n================================")
    print("       GIT AUTOMATION TOOL")
    print("================================")
    print("1. Commit & Push")
    print("2. Check Status")
    print("3. Initialize Repository")
    print("4. Clone Repository")
    print("5. Pull Changes")
    print("6. View Changes")
    print("7. Commit History")
    print("8. Branch Manager")
    print("0. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        commit_and_push()

    elif choice == "2":
        check_status()

    elif choice == "3":
        initialize_repository()

    elif choice == "4":
        clone_repo()

    elif choice == "5":
        pull_changes()

    elif choice == "6":
        view_changes()

    elif choice == "7":
        commit_history()

    elif choice == "8":
        branch_manager()

    elif choice == "0":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please select 0, 1, 2, 3, 4, 5, 6 or 7.")