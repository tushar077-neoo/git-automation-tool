# 🚀 Git Automation Tool

> **A beginner-friendly Python CLI that simplifies common Git and filesystem operations through menu-driven actions.**

Git can be intimidating when you're starting out.

Commands like `git add`, `git commit`, `git push`, `git pull`, branches, remotes, repository setup, and file management are powerful—but remembering every command and option isn't always convenient.

**Git Automation Tool** is a Python-based command-line application designed to simplify common Git workflows and basic filesystem operations behind a clean, interactive interface.

---

## ✨ What is this?

**Git Automation Tool** is a lightweight Python CLI application that provides separate managers for:

- 🔧 Git operations
- 🌿 Branch management
- 📁 File and folder operations

Instead of manually remembering commands such as:

```bash
git status
git add .
git commit -m "message"
git push
git pull
git branch
git switch
```

you interact with the application through simple menus.

```text
================================
       GIT AUTOMATION TOOL
================================
1. Git Manager
2. Branch Manager
3. File Manager
0. Exit
================================
```

The goal is **not to replace Git**.

The goal is to make common workflows easier to use while demonstrating how Python can automate command-line tools and interact with the filesystem.

---

# 🎯 Project Goals

This project was built around a few simple goals:

- 🐍 Practice Python through a real project
- ⚙️ Learn `subprocess` and external command execution
- 🔧 Automate repetitive Git workflows
- 🧠 Understand Git operations instead of blindly memorizing commands
- 🖥️ Build a beginner-friendly CLI
- 🧱 Learn modular Python project structure
- 📁 Practice filesystem automation using `pathlib`
- 🛡️ Handle common errors safely
- 📈 Build a foundation for reusable Python tools

---

# 🛠️ Current Features

The application is divided into three main managers.

```text
Git Automation Tool
│
├── Git Manager
├── Branch Manager
└── File Manager
```

---

# 🔧 1️⃣ Git Manager

The Git Manager provides a dedicated submenu for common Git operations.

```text
================================
          GIT MANAGER
================================
1. Commit & Push
2. Check Status
3. Initialize Repository
4. Clone Repository
5. Pull Changes
6. View Changes
7. Commit History
0. Back
================================
```

## Commit & Push

Automatically performs:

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

## Check Status

Uses:

```bash
git status --porcelain
```

to determine whether the working tree contains changes.

Example:

```text
Changes detected
 M git_automate.py
 M CLI.py
?? README.md
```

If nothing has changed:

```text
No changes detected!
```

---

## Initialize Repository

Checks whether the current directory is already a Git repository.

If it isn't, the tool can initialize one using:

```bash
git init
```

---

## Clone Repository

Clone a remote Git repository by providing:

- 🌐 Repository URL
- 📁 Destination folder

Internally:

```bash
git clone <url> <destination>
```

---

## Pull Changes

Pull the latest changes from the configured remote repository:

```bash
git pull
```

---

## View Changes

Displays the actual changes made to tracked files using:

```bash
git diff
```

Unlike `git status`, which tells you **which files changed**, `git diff` shows **what changed**.

---

## Commit History

Displays a compact commit history using:

```bash
git log --oneline
```

Example:

```text
a31f2c4 Add file manager
9f8a721 Add branch manager
c41d8e2 Add Git manager
72ac91f Initial commit
```

---

# 🌿 2️⃣ Branch Manager

The Branch Manager provides a separate submenu for common branch operations.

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

## List Branches

Uses:

```bash
git branch
```

to display available local branches.

---

## Create Branch

Uses:

```bash
git switch -c <branch-name>
```

This creates a new branch and switches to it.

---

## Switch Branch

Uses:

```bash
git switch <branch-name>
```

to switch to an existing branch.

---

## Delete Branch

Uses:

```bash
git branch -d <branch-name>
```

The tool uses Git's safer `-d` deletion mode rather than force-deleting branches with `-D`.

---

# 📁 3️⃣ File Manager

The File Manager provides basic filesystem operations using Python's built-in `pathlib` module.

```text
================================
          FILE MANAGER
================================
1. Create File
2. Delete File
3. Create Folder
4. Delete Folder
5. List Directory
0. Back
================================
```

## Create File

Creates an empty file using:

```python
Path.touch()
```

## Delete File

Checks that the path exists and is actually a file before using:

```python
Path.unlink()
```

## Create Folder

Creates a directory using:

```python
Path.mkdir()
```

## Delete Folder

Deletes an empty directory using:

```python
Path.rmdir()
```

Recursive deletion is intentionally not included in the current version.

## List Directory

Displays files and folders inside a selected directory using:

```python
Path.iterdir()
```

Example:

```text
Enter directory name: .

[File] CLI.py
[File] git_automate.py
[File] branch_manager.py
[File] file_operations.py
[Folder] .git
```

---

# 🧠 How It Works

The project uses Python's `subprocess` module to communicate with Git.

At the center of the Git functionality is:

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

This allows the application to write:

```python
run_git('status', '--porcelain')
```

instead of repeatedly writing `subprocess.run(...)`.

The filesystem functionality uses Python's `pathlib` instead of shell commands.

---

# 🏗️ Project Structure

```text
Git Automation Tool/
│
├── CLI.py
├── git_automate.py
├── branch_manager.py
├── file_operations.py
├── README.md
└── .gitignore
```

### `CLI.py`
Handles the main application menu and navigation.

### `git_automate.py`
Contains Git automation logic and the Git Manager.

### `branch_manager.py`
Contains branch-specific functionality.

### `file_operations.py`
Contains filesystem operations and the File Manager.

### `.gitignore`
Ignores generated Python files such as:

```text
__pycache__/
*.pyc
```

---

# 🔄 Application Architecture

```text
                         ┌──────────────┐
                         │    CLI.py    │
                         │  Main Menu   │
                         └──────┬───────┘
                                │
              ┌─────────────────┼─────────────────┐
              │                 │                 │
              ▼                 ▼                 ▼
       ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
       │ Git Manager │  │   Branch     │  │    File      │
       │             │  │   Manager    │  │   Manager    │
       └──────┬──────┘  └──────┬───────┘  └──────┬───────┘
              │                 │                 │
              ▼                 ▼                 ▼
      git_automate.py    branch_manager.py  file_operations.py
              │                                   │
              ▼                                   ▼
          run_git()                            pathlib
              │                                   │
              ▼                                   ▼
       subprocess.run()                     Filesystem
              │
              ▼
             Git
```

---

# 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Main programming language |
| ⚙️ `subprocess` | Execute Git commands from Python |
| 📁 `pathlib` | Filesystem operations |
| 🔀 Git | Version control system |
| 💻 CLI | User interface |
| 🗂️ GitHub | Remote repository hosting |

### Python concepts used

- Variables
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
- `pathlib`
- `Path`
- `exists()`
- `is_file()`
- `is_dir()`
- `iterdir()`
- Modular application architecture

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

## 2. Clone the Project

```bash
git clone https://github.com/tushar077-neoo/git-automation-tool.git
```

Enter the directory:

```bash
cd git-automation-tool
```

## 3. Run the Application

```bash
python CLI.py
```

---

# ⚠️ Important Notes

### Git must be installed

This application calls the `git` executable through Python. If Git isn't installed or isn't available in your system `PATH`, Git operations will fail.

### Repository context matters

Some commands require the current directory to be a Git repository.

### Clone destinations

Git normally requires the destination directory for a clone to be empty or otherwise suitable for cloning.

### Folder deletion

The File Manager uses `Path.rmdir()`, which only removes empty directories.

---

# 🔐 Safety

The current version intentionally avoids destructive Git operations such as:

```text
git reset --hard
git push --force
git branch -D
git clean -fd
```

---

# 🗺️ Roadmap

## ✅ Git Operations

- [x] Commit & Push
- [x] Check Status
- [x] Initialize Repository
- [x] Clone Repository
- [x] Pull Changes
- [x] View Changes
- [x] Commit History

## ✅ Branch Operations

- [x] Branch Manager
- [x] List Branches
- [x] Create Branch
- [x] Switch Branch
- [x] Delete Branch

## ✅ Filesystem Operations

- [x] File Manager
- [x] Create File
- [x] Delete File
- [x] Create Folder
- [x] Delete Folder
- [x] List Directory
- [x] File/folder validation

## 🔜 Packaging

The next major stage is converting the project into a reusable Python package.

Planned architecture:

```text
git-automation-tool/
│
├── git_automation/
│   ├── __init__.py
│   ├── git.py
│   ├── branches.py
│   └── files.py
│
├── CLI.py
├── pyproject.toml
├── README.md
└── .gitignore
```

The goal is to make the tool installable and reusable from other Python projects.

---

# 📚 Learning Journey

```text
Python Basics
      ↓
Functions
      ↓
Loops & Conditions
      ↓
Modules
      ↓
Exception Handling
      ↓
subprocess
      ↓
Git CLI
      ↓
Git Automation
      ↓
CLI Design
      ↓
pathlib
      ↓
Filesystem Automation
      ↓
Modular Architecture
      ↓
Python Packaging
```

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

---

# 📜 License

License information will be added as the project matures.

---

# 👨‍💻 Author

**Tushar aka Neooo**

Computer Application Student  
Interested in Python, Cloud Computing, Automation, DevOps, and Software Development.

---

<div align="center">

### 🐍 Built with Python • ⚙️ Powered by Git • 📁 Filesystem Automation

**Git Automation Tool**

</div>
