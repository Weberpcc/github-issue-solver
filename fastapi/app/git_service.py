import os
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List

# Directories to ignore while scanning the repository
IGNORE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build",
    ".idea",
    ".vscode",
}

# Maximum file size to read (100 KB)
MAX_FILE_SIZE = 100 * 1024

# File extensions considered safe to read
TEXT_FILE_EXTENSIONS = {
    ".py",
    ".java",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".html",
    ".css",
    ".scss",
    ".json",
    ".xml",
    ".yml",
    ".yaml",
    ".md",
    ".txt",
    ".properties",
    ".sql",
    ".go",
    ".rs",
    ".c",
    ".cpp",
    ".h",
    ".hpp",
    ".kt",
    ".swift",
    ".php",
    ".rb",
    ".sh",
    ".dockerfile",
    ".env",
}


def get_workspace_path() -> Path:
    """
    Returns the workspace directory where repositories are cloned.
    Creates it if it doesn't exist.
    """
    workspace = Path(__file__).parent / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)
    return workspace


def remove_existing_clone(repo_name: str) -> None:
    """
    Removes an existing clone if it exists.
    """
    repo_path = get_workspace_path() / repo_name

    if repo_path.exists():
        shutil.rmtree(repo_path)


def build_authenticated_clone_url(clone_url: str) -> str:
    """
    Builds an authenticated GitHub clone URL using GITHUB_TOKEN.

    Example:
        https://github.com/user/repo.git

    becomes

        https://<TOKEN>@github.com/user/repo.git
    """

    token = os.getenv("GITHUB_TOKEN")

    if not token:
        raise RuntimeError("GITHUB_TOKEN environment variable is not configured.")

    if not clone_url.startswith("https://github.com/"):
        return clone_url

    return clone_url.replace(
        "https://",
        f"https://{token}@",
        1,
    )


def clone_repository(
    clone_url: str,
    repo_name: str,
) -> Path:
    """
    Clone a GitHub repository using authenticated HTTPS.
    """

    workspace = get_workspace_path()
    destination = workspace / repo_name

    remove_existing_clone(repo_name)

    authenticated_url = build_authenticated_clone_url(clone_url)

    print(f"Cloning repository: {repo_name}")

    result = subprocess.run(
        [
            "git",
            "clone",
            authenticated_url,
            str(destination),
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"""
Repository clone failed.

Repository:
{repo_name}

STDOUT:
{result.stdout}

STDERR:
{result.stderr}
"""
        )

    print(f"Repository cloned successfully to: {destination}")

    return destination


def list_repository_files(repo_path: Path) -> List[str]:
    """
    Recursively lists all repository files while skipping
    unnecessary directories.
    """

    files = []

    for path in repo_path.rglob("*"):

        if any(part in IGNORE_DIRS for part in path.parts):
            continue

        if path.is_file():
            files.append(str(path.relative_to(repo_path)))

    files.sort()

    return files


def read_repository_files(
    repo_path: Path,
    relevant_files: List[str],
) -> Dict[str, str]:
    """
    Reads the contents of AI-selected files.
    """

    file_contents = {}

    for relative_path in relevant_files:

        file_path = repo_path / relative_path

        if not file_path.exists():
            print(f"Skipping missing file: {relative_path}")
            continue

        if file_path.is_dir():
            continue

        if (
            file_path.suffix
            and file_path.suffix.lower() not in TEXT_FILE_EXTENSIONS
        ):
            print(f"Skipping unsupported file: {relative_path}")
            continue

        try:
            if file_path.stat().st_size > MAX_FILE_SIZE:
                print(f"Skipping large file: {relative_path}")
                continue
        except OSError:
            continue

        try:
            file_contents[relative_path] = file_path.read_text(
                encoding="utf-8",
                errors="ignore",
            )

        except Exception as e:
            print(f"Could not read {relative_path}: {e}")

    return file_contents