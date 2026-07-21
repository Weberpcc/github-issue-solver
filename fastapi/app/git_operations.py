import subprocess
from pathlib import Path


def run_git_command(
    repository_path: str,
    *args: str,
) -> str:
    """
    Executes a git command inside the specified repository.
    """

    repository = Path(repository_path).resolve()

    result = subprocess.run(
        ["git", *args],
        cwd=repository,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"""
Git command failed.

Repository:
{repository}

Command:
git {' '.join(args)}

Exit Code:
{result.returncode}

STDOUT:
{result.stdout}

STDERR:
{result.stderr}
"""
        )

    return result.stdout.strip()


def checkout_branch(
    repository_path: str,
    branch_name: str,
) -> str:
    """
    Checks out an existing branch.
    """

    run_git_command(
        repository_path,
        "checkout",
        branch_name,
    )

    return branch_name


def create_branch(
    repository_path: str,
    branch_name: str,
) -> str:
    """
    Creates and checks out a new branch.
    """

    run_git_command(
        repository_path,
        "checkout",
        "-b",
        branch_name,
    )

    return branch_name


def get_current_branch(
    repository_path: str,
) -> str:
    """
    Returns the current branch.
    """

    return run_git_command(
        repository_path,
        "branch",
        "--show-current",
    )


def has_changes(
    repository_path: str,
) -> bool:
    """
    Returns True if repository contains unstaged or staged changes.
    """

    output = run_git_command(
        repository_path,
        "status",
        "--porcelain",
    )

    return bool(output.strip())


def stage_changes(
    repository_path: str,
) -> None:
    """
    Stages every modified file.
    """

    run_git_command(
        repository_path,
        "add",
        ".",
    )


def commit_changes(
    repository_path: str,
    message: str,
) -> str:
    """
    Commits staged changes and returns commit SHA.
    """

    run_git_command(
        repository_path,
        "commit",
        "-m",
        message,
    )

    return run_git_command(
        repository_path,
        "rev-parse",
        "HEAD",
    )


def push_branch(
    repository_path: str,
    branch_name: str,
) -> str:
    """
    Pushes the branch to origin.
    """

    run_git_command(
        repository_path,
        "push",
        "--set-upstream",
        "origin",
        branch_name,
    )

    return branch_name


def perform_git_operations(
    repository_path: str,
    branch_name: str,
    commit_message: str,
) -> dict:
    """
    Complete Git workflow.

    Check Changes
        ↓
    Create Branch
        ↓
    Stage Changes
        ↓
    Commit
        ↓
    Push
    """

    if not has_changes(repository_path):
        return {
            "branch": None,
            "commit": None,
            "pushed": False,
            "message": "No changes detected.",
        }

    create_branch(
        repository_path,
        branch_name,
    )

    stage_changes(
        repository_path,
    )

    commit_sha = commit_changes(
        repository_path,
        commit_message,
    )

    push_branch(
        repository_path,
        branch_name,
    )

    return {
        "branch": branch_name,
        "commit": commit_sha,
        "pushed": True,
        "message": "Git operations completed successfully.",
    }