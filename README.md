# 🚀 Git Automation Tool

> **A beginner-friendly Git CLI that turns common Git workflows into simple menu-driven actions.**

Git can be intimidating when you're starting out.  
Commands like `git add`, `git commit`, `git push`, `git pull`, branches, remotes, and repository setup are powerful—but remembering every command and option isn't always convenient.

**Git Automation Tool** is a Python-based command-line application designed to simplify those everyday Git operations behind a clean, interactive interface.

---

## ✨ What is this?

**Git Automation Tool** is a lightweight Python project that provides a simple menu for common Git workflows.

Instead of remembering commands such as:

```bash
git status
git add .
git commit -m "message"
git push
git pull
git branch
git switch -c feature
```

you interact with the tool like this:

```text
================================
       GIT AUTOMATION TOOL
================================
1. Commit & Push
2. Check Status
3. Initialize Repository
4. Clone Repository
5. Pull Changes
6. View Changes
7. Commit History
8. Branch Manager
0. Exit
================================
```

The goal is **not to replace Git**.

The goal is to make common Git workflows easier to use while also demonstrating how Python can automate command-line tools.

---

# 🎯 Project Goals

This project was built around a few simple goals:

- 🐍 Practice Python through a real project
- ⚙️ Learn `subprocess` and external command execution
- 🔧 Automate repetitive Git workflows
- 🧠 Understand Git operations instead of blindly memorizing commands
- 🖥️ Build a beginner-friendly CLI
- 🧱 Practice modular Python project structure
- 📈 Gradually expand the tool without turning it into an unnecessarily complex Git client

---

# 🛠️ Current Features

## 1️⃣ Commit & Push

Automatically performs the basic workflow:

```text
Check for changes
      ↓
Ask for commit message
      ↓
git add .
      ↓
git commit
      ↓
git push
```

The tool also prevents an empty commit message.

---

## 2️⃣ Check Status

Uses:

```bash
git status --porcelain
```

to determine whether the working tree contains changes.

Example:

```text
Changes detected
 M git_automate.py
 M main.py
?? README.md
```

If nothing has changed:

```text
No changes detected!
```

---

## 3️⃣ Initialize Repository

Checks whether the current directory is already a Git repository.

If it isn't, the tool can initialize one using:

```bash
git init
```

---

## 4️⃣ Clone Repository

Clone a remote Git repository by providing:

- 🌐 Repository URL
- 📁 Destination folder

Internally:

```bash
git clone <url> <destination>
```

---

## 5️⃣ Pull Changes

Pull the latest changes from the configured remote repository:

```bash
git pull
```

Useful when working on a repository from multiple machines or with other contributors.

---

## 6️⃣ View Changes

Displays the actual changes made to tracked files using:

```bash
git diff
```

Unlike `git status`, which tells you **which files changed**, `git diff` shows **what changed**.

---

## 7️⃣ Commit History

Displays a compact commit history using:

```bash
git log --oneline
```

Example:

```text
a31f2c4 Add branch manager
9f8a721 Add clone repository
c41d8e2 Add status option
72ac91f Initial commit
```

---

# 🌿 8️⃣ Branch Manager

The Branch Manager provides a dedicated submenu for common branch operations:

```text
================================
         BRANCH MANAGER
================================
1. List Branches
2. Create Branch
3. Switch Branch
4. Delete Branch
0. Back
================================
```

### 📋 List Branches

```bash
git branch
```

### ➕ Create Branch

```bash
git switch -c <branch-name>
```

Creates a branch and switches to it.

### 🔀 Switch Branch

```bash
git switch <branch-name>
```

### 🗑️ Delete Branch

```bash
git branch -d <branch-name>
```

The tool uses Git's safer `-d` deletion mode rather than force-deleting branches with `-D`.

---

# 🧠 How It Works

The project uses Python's `subprocess` module to communicate with Git.

At the center of the application is a helper function:

```python
def run_git(*command):
    result = subprocess.run(
        ['git'] + list(command),
        capture_output=True,
        text=True,
        check=True
    )

    return result
```

This allows the rest of the application to write:

```python
run_git('status', '--porcelain')
```

instead of repeatedly writing:

```python
subprocess.run(...)
```

The command:

```python
run_git('status', '--porcelain')
```

eventually becomes:

```bash
git status --porcelain
```

---

# 🏗️ Project Structure

Current structure:

```text
Git Automation Tool/
│
├── main.py
│
├── git_automate.py
│
├── .gitignore
│
└── .git/
```

### `main.py`

Handles the **user interface and menu system**.

Its job is essentially:

```text
What does the user want to do?
              ↓
Call the appropriate function
```

---

### `git_automate.py`

Contains the actual **Git automation logic**.

Current responsibilities include:

```text
run_git()
commit_and_push()
check_status()
initialize_repository()
clone_repo()
pull_changes()
view_changes()
commit_history()

list_branches()
create_branch()
switch_branch()
delete_branch()
branch_manager()
```

---

### `.gitignore`

Prevents generated Python files such as:

```text
__pycache__/
*.pyc
```

from being tracked by Git.

---

# 🔄 Application Flow

The overall architecture currently looks like this:

```text
                         ┌──────────────┐
                         │   main.py    │
                         │  Main Menu   │
                         └──────┬───────┘
                                │
             ┌──────────────────┼──────────────────┐
             │                  │                  │
             ▼                  ▼                  ▼
       Git Operations      Branch Manager      Exit
             │                  │
             ▼                  ▼
      git_automate.py     Branch Functions
             │
             ▼
          run_git()
             │
             ▼
      subprocess.run()
             │
             ▼
            Git
```

This separation keeps the interface and Git implementation independent.

---

# 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Main programming language |
| ⚙️ `subprocess` | Execute Git commands from Python |
| 🔀 Git | Version control system |
| 💻 CLI | User interface |
| 🗂️ GitHub | Remote repository hosting |

### Python concepts currently used

- Functions
- `while` loops
- `if / elif / else`
- User input
- Modules and imports
- Exception handling
- `try / except`
- `subprocess.run()`
- `stdout`
- `stderr`
- `check=True`
- `CalledProcessError`
- String processing
- Basic application architecture

---

# 🚦 Getting Started

## 1. Requirements

You need:

- Python 3.x
- Git
- A terminal / PowerShell
- Git configured on your system

Check Python:

```bash
python --version
```

Check Git:

```bash
git --version
```

---

## 2. Clone the Project

```bash
git clone https://github.com/tushar077-neoo/git-automation-tool.git
```

Enter the directory:

```bash
cd git-automation-tool
```

---

## 3. Run the Application

```bash
python main.py
```

You should see the interactive menu.

---

# ⚠️ Important Notes

### Git must be installed

This application calls the `git` executable through Python.

If Git isn't installed or isn't available in your system `PATH`, Git operations will fail.

### Repository context matters

Some commands, such as:

```bash
git status
git pull
git log
git branch
```

require the current directory to be a Git repository.

### Clone destinations

Git normally requires the destination directory for a clone to be empty or otherwise suitable for cloning.

---

# 🔐 Safety

This tool executes Git commands on your behalf.

Some Git operations can modify files, branches, commits, and remote repositories.

The current version intentionally focuses on relatively common workflows and avoids dangerous operations such as:

```text
git reset --hard
git push --force
git branch -D
git clean -fd
```

These may be considered for future versions only with appropriate safeguards.

---

# 🗺️ Roadmap

The project is being developed incrementally.

## ✅ Git Core

- [x] Commit & Push
- [x] Check Status
- [x] Initialize Repository
- [x] Clone Repository
- [x] Pull Changes
- [x] View Changes
- [x] Commit History
- [x] Branch Manager
- [x] List Branches
- [x] Create Branch
- [x] Switch Branch
- [x] Delete Branch

## 🔜 Filesystem Operations

A separate module will handle filesystem operations using Python's `pathlib`.

Planned features:

- [ ] Create File
- [ ] Delete File
- [ ] Create Folder
- [ ] Delete Folder
- [ ] Rename File
- [ ] Rename Folder
- [ ] List Files
- [ ] File/folder validation

Planned architecture:

```text
main.py
   │
   ├───────────────┐
   ▼               ▼
git_automate.py   file_operations.py
   │               │
   ▼               ▼
subprocess       pathlib
   │               │
   ▼               ▼
 Git            Filesystem
```

---

# 🚀 Future Ideas

Once the core functionality is stable, possible improvements include:

### 🎨 Better CLI

- Colored output
- Better formatting
- Clearer success/error messages
- Cleaner menus
- Keyboard-friendly navigation

### 🧪 Validation

- Validate repository URLs
- Validate branch names
- Validate filesystem paths
- Detect Git installation
- Detect repository state
- Detect configured remotes

### 🌐 Remote Management

Potential features:

```text
View Remote
Add Remote
Remove Remote
```

### 🌿 Advanced Branching

Potential future features:

```text
Merge Branch
Rename Branch
View Remote Branches
```

### 📊 Project Information

Potential future features:

```text
Repository Information
Current Branch
Remote URL
Number of Commits
Changed Files
```

---

# 🧩 Why This Project?

This project is intentionally being developed as a **learning project**, not as a full replacement for Git.

The goal is to understand how software can:

```text
Python
   ↓
Interact with the operating system
   ↓
Execute external CLI programs
   ↓
Capture their output
   ↓
Handle errors
   ↓
Present the functionality through an interface
```

Git is simply the first system being automated.

The same concepts can later be applied to other command-line tools and automation workflows.

---

# 📚 Learning Journey

This project covers an important progression:

```text
Python Basics
      ↓
Functions
      ↓
Modules
      ↓
Exception Handling
      ↓
subprocess
      ↓
Git CLI
      ↓
Automation
      ↓
CLI Design
      ↓
Filesystem Automation
      ↓
Larger Python Applications
```

The project is deliberately being built **feature by feature**, so each addition introduces a new programming concept instead of hiding everything behind a framework.

---

# 🤝 Contributing

This is currently a personal learning project, but suggestions and improvements are welcome.

If you want to experiment:

1. Fork the repository
2. Create a branch
3. Make your changes
4. Commit your changes
5. Push the branch
6. Open a pull request

Ironically, you can use the **Git Automation Tool itself** to perform several of these steps. 😉

---

# 📜 License

License information will be added as the project matures.

---

# 👨‍💻 Author

**Tushar aka Neooo**

Computer Application Student  
Interested in Python, Cloud Computing, Automation, and Software Development.

---

## ⭐ If You Find This Project Useful

Give the repository a ⭐ on GitHub.

More importantly, if you're learning Python yourself:

> **Don't just memorize commands. Build something that forces you to understand them.**

---

<div align="center">

### 🐍 Built with Python • ⚙️ Powered by Git • 🚀 Built for Learning

**Git Automation Tool**

</div>
