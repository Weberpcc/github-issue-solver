from app.github_api_service import (
    create_pull_request,
    find_pull_request_by_branch,
)

OWNER = "Weberpcc"
REPOSITORY = "github-issue-solver"

HEAD_BRANCH = "feature/test-1784647474"

BASE_BRANCH = "main"

TITLE = "AI Test Pull Request"

BODY = """
This PR was automatically created by the GitHub Issue Solver Agent.

Phase 7.3 Validation Test
"""


def main():

    print()

    print("Checking for existing pull request...")

    existing = find_pull_request_by_branch(
        OWNER,
        REPOSITORY,
        HEAD_BRANCH,
    )

    if existing:
        print()
        print("Existing Pull Request Found")
        print(existing["html_url"])
        return

    print()
    print("Creating Pull Request...")

    pr = create_pull_request(
        owner=OWNER,
        repository=REPOSITORY,
        title=TITLE,
        body=BODY,
        head_branch=HEAD_BRANCH,
        base_branch=BASE_BRANCH,
    )

    print()
    print("SUCCESS")
    print(pr["html_url"])


if __name__ == "__main__":
    main()