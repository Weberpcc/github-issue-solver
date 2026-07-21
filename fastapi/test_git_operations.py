import time
from pathlib import Path

from app.git_operations import perform_git_operations


def main():
    repository_path = "/app/app/workspace/github-issue-solver"

    # Make a change
    readme = Path(repository_path) / "README.md"

    with open(readme, "a", encoding="utf-8") as file:
        file.write(f"\nAI Test {time.time()}\n")

    result = perform_git_operations(
        repository_path=repository_path,
        branch_name=f"feature/test-{int(time.time())}",
        commit_message="AI Test Commit",
    )

    print(result)


if __name__ == "__main__":
    main()