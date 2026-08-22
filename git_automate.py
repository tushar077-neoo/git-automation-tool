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
        