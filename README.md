# Git Automation Tool

A beginner-friendly Python CLI tool that automates common Git and file-management operations.

## Features

### Git Manager
- Commit & Push
- Check Status
- Initialize Repository
- Clone Repository
- Pull Changes
- View Changes
- Commit History

### Branch Manager
- List branches
- Create a branch
- Switch branches
- Delete a branch

### File Manager
- Create a file
- Delete a file
- Create a folder
- Delete a folder
- List directory contents

## Project Structure

```text
git-automation-tool/
│
├── git_automation/
│   ├── __init__.py
│   ├── cli.py
│   ├── git.py
│   ├── branches.py
│   └── files.py
│
├── pyproject.toml
├── README.md
└── .gitignore
```

### Modules

| File | Purpose |
|---|---|
| `cli.py` | Main application menu |
| `git.py` | Git operations |
| `branches.py` | Branch management |
| `files.py` | File and folder management |
| `__init__.py` | Python package initialization |
| `pyproject.toml` | Package and installation configuration |
| `.gitignore` | Ignores generated/unnecessary files |

## Requirements

- Python 3.12+
- Git
- Windows, Linux, or macOS

Check Python:

```bash
python --version
```

Check Git:

```bash
git --version
```

## Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Enter the project directory:

```bash
cd git-automation-tool
```

Install the package:

```bash
python -m pip install -e .
```

The `-e` option installs the project in editable mode, so changes to the source code are reflected without reinstalling the package.

## Running the Tool

After installation:

```bash
git-auto
```

The main menu is:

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

You can also run it as a Python module from the project directory:

```bash
python -m git_automation.cli
```

## Using It From Another Folder

After installation, the CLI can be launched from another directory:

```bash
cd C:\Users\YourName
git-auto
```

Git operations are executed against the repository associated with the directory in which the command is run.

## How It Works

The project uses Python's `subprocess` module to execute Git commands from Python.

For example:

```bash
git status
```

is executed programmatically and its output is captured and displayed by the application.

The project uses `pathlib` for file and directory operations.

## Package Architecture

```text
git_automation/
│
├── cli.py
│    ├── git.py
│    ├── branches.py
│    └── files.py
```

The CLI imports the three managers and provides the main navigation menu.

The console command is configured in `pyproject.toml`:

```toml
[project.scripts]
git-auto = "git_automation.cli:main"
```

This creates the `git-auto` command after installation.

## Learning Objectives

This project was built as a practical Python project to understand:

- Python modules and packages
- Imports
- `subprocess`
- Git CLI automation
- File handling
- `pathlib`
- Exception handling
- Command-line interfaces
- Project organization
- `pyproject.toml`
- Editable package installation
- Console script entry points

## Future Improvements

Possible improvements include:

- Automatic commit message generation
- GitHub repository creation
- Remote management
- Merge and rebase support
- Git stash management
- Configuration files
- Logging
- Automated testing
- Cross-platform improvements
- Publishing the package to PyPI

## Author

**Tushar Singh**

BCA Student | Cloud Computing & DevOps

## License

This project is intended for learning and educational purposes.
