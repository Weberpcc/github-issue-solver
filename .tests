from app.git_service import (
    clone_repository,
    list_repository_files,
    read_repository_files,
)

from app.llm_service import (
    select_relevant_files,
)

from app.context_builder import (
    build_repository_context,
)


# -----------------------------
# Test Repository
# -----------------------------
clone_url = "https://github.com/Weberpcc/github-issue-solver.git"
repo_name = "github-issue-solver"

issue_title = "Dark mode is slow"

issue_body = """
Switching between light mode and dark mode
takes around 3 seconds.
"""


# -----------------------------
# Clone Repository
# -----------------------------
repo_path = clone_repository(
    clone_url,
    repo_name,
)


# -----------------------------
# List Repository Files
# -----------------------------
repository_files = list_repository_files(
    repo_path,
)


# -----------------------------
# AI Select Relevant Files
# -----------------------------
relevant_files = select_relevant_files(
    issue_title,
    issue_body,
    repository_files,
)


# -----------------------------
# Read Relevant Files
# -----------------------------
file_contents = read_repository_files(
    repo_path,
    relevant_files,
)


# -----------------------------
# Build Repository Context
# -----------------------------
context = build_repository_context(
    issue_title=issue_title,
    issue_body=issue_body,
    repo_name=repo_name,
    relevant_files=relevant_files,
    file_contents=file_contents,
)


print("\n")
print("=" * 80)
print("REPOSITORY CONTEXT")
print("=" * 80)
print()

# Print only the first 2500 characters
print(context[:2500])