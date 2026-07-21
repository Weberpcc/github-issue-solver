from app.git_service import (
    clone_repository,
    list_repository_files,
)


def main():

    clone_url = "https://github.com/Weberpcc/github-issue-solver.git"
    repo_name = "github-issue-solver"

    repo_path = clone_repository(
        clone_url=clone_url,
        repo_name=repo_name,
    )

    print("\nRepository Path:")
    print(repo_path)

    print("\nRepository Files")
    print("=" * 60)

    files = list_repository_files(repo_path)

    print(f"Total Files: {len(files)}\n")

    for file in files:
        print(file)


if __name__ == "__main__":
    main()