from app.github_api_service import get_repository


def main():
    repo = get_repository(
        owner="Weberpcc",
        repository="github-issue-solver",
    )

    print("Repository Name :", repo["name"])
    print("Full Name       :", repo["full_name"])
    print("Default Branch  :", repo["default_branch"])
    print("Private         :", repo["private"])


if __name__ == "__main__":
    main()