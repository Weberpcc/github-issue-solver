from pathlib import Path
import shutil
import subprocess
from typing import List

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


def clone_repository(clone_url: str, repo_name: str) -> Path:
    """
    Clone a GitHub repository.

    Args:
        clone_url: HTTPS clone URL
        repo_name: Repository name

    Returns:
        Local repository path
    """

    workspace = get_workspace_path()
    destination = workspace / repo_name

    remove_existing_clone(repo_name)

    print(f"Cloning repository: {clone_url}")

    subprocess.run(
        [
            "git",
            "clone",
            "--depth",
            "1",
            clone_url,
            str(destination),
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    print(f"Repository cloned successfully to: {destination}")

    return destination


def list_repository_files(repo_path: Path) -> List[str]:
    """
    Recursively lists all repository files while skipping
    unnecessary directories.

    Args:
        repo_path: Local repository path

    Returns:
        List of relative file paths.
    """

    files = []

    for path in repo_path.rglob("*"):

        # Skip ignored directories
        if any(part in IGNORE_DIRS for part in path.parts):
            continue

        if path.is_file():
            files.append(
                str(path.relative_to(repo_path))
            )

    files.sort()

    return files