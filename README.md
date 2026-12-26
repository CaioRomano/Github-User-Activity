# GitHub User Activity

**English** | [Português](README.pt-BR.md)

A command-line tool that shows the recent public activity of a GitHub user in the terminal.

It is written in Python, has no third-party dependencies and does not require a GitHub account or token.

## Usage

```
github-user-activity github-activity <github-username>
```

| Argument | Description |
|---|---|
| `github-activity` | Fixed word that starts the script |
| `<github-username>` | GitHub user whose activity will be shown |

Example:

```
$ uv run github-user-activity github-activity CaioRomano
Output:
- Deleted branch feat/create-api in CaioRomano/Github-User-Activity
- Created branch feat/formatters in CaioRomano/Github-User-Activity
- Pushed 5 commits to CaioRomano/Github-User-Activity
```

If the user has no recent public activity, only `Output:` is printed. Use `--help` to see the available arguments.

## How it works

1. **CLI** (`cli/`): reads the arguments and validates the username.
2. **API** (`api/`): fetches the user's recent events from the GitHub API. For each push, a second request gets the number of commits.
3. **Formatters** (`formatters/`): turn each event into a readable message, according to its type.

`main.py` connects these parts. API errors, such as a user that doesn't exist, are shown as a message in the terminal.

> **Note:** without authentication, GitHub allows 60 requests per hour. Each run uses one request, plus one for each push listed.

> **Limitation:** pushes are only supported in repositories owned by the user. If the recent activity includes a push to a repository of an organization or of another user, the list stops at that event with a "username not found" message.

## Requirements

- **Windows or Ubuntu**, the systems on which the project is tested.
- **[Python](https://www.python.org/) 3.13 or later.** uv downloads it automatically if it is missing.
- **[uv](https://docs.astral.sh/uv/)**, to install and run the project.
- **[Git](https://git-scm.com/)**, to clone the repository.
- **Internet access**, to reach the GitHub API.

There are no third-party Python packages to install: the project uses only the standard library.

## Installation

### Windows (PowerShell)

1. Install uv, then reopen the terminal:

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Clone the repository:

   ```powershell
   git clone https://github.com/CaioRomano/Github-User-Activity.git
   cd Github-User-Activity
   ```

3. Install the project:

   ```powershell
   uv sync
   ```

### Ubuntu

1. Install Git, curl and uv, then reopen the terminal:

   ```bash
   sudo apt update
   sudo apt install -y git curl
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone the repository:

   ```bash
   git clone https://github.com/CaioRomano/Github-User-Activity.git
   cd Github-User-Activity
   ```

3. Install the project:

   ```bash
   uv sync
   ```

## Running the project

Run the commands below from the project folder. They work on both Windows and Ubuntu and produce the same result. Replace `octocat` with the username you want.

**Project command** (recommended), defined in `pyproject.toml`:

```
uv run github-user-activity github-activity octocat
```

**Package**, through `__main__.py`:

```
uv run python -m github_user_activity github-activity octocat
```

**Main file**, through `main.py`:

```
uv run python src/github_user_activity/main.py github-activity octocat
```

### Without `uv run`

Activate the virtual environment created by `uv sync`:

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# Ubuntu
source .venv/bin/activate
```

Then run any of the commands above without `uv run`:

```
github-user-activity github-activity octocat
```

### Without cloning the repository

With uv and Git installed, run it directly from GitHub:

```
uvx --from git+https://github.com/CaioRomano/Github-User-Activity github-user-activity github-activity octocat
```

## Running the tests

```
uv run python -m unittest -v
```
