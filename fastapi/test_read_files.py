from app.git_service import (
    clone_repository,
    list_repository_files,
    read_repository_files,
)

from app.llm_service import select_relevant_files

clone_url = "https://github.com/Weberpcc/github-issue-solver.git"
repo_name = "github-issue-solver"

repo_path = clone_repository(
    clone_url,
    repo_name,
)

files = list_repository_files(repo_path)

selected = select_relevant_files(
    issue_title="Dark mode is slow",
    issue_body="Theme switching freezes the UI.",
    repository_files=files,
)

contents = read_repository_files(
    repo_path,
    selected,
)

print("\n========== FILE CONTENTS ==========\n")

for filename, code in contents.items():
    print("=" * 80)
    print(filename)
    print("=" * 80)
    print(code[:500])      # first 500 chars only
    print()