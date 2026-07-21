from app.workflow_service import execute_issue_workflow


def analyze_github_issue(
    owner: str,
    repository: str,
    clone_url: str,
    issue_title: str,
    issue_body: str,
):
    """
    Executes the complete GitHub Issue Solver workflow.

    This service acts as the entry point for GitHub issue processing
    and delegates the entire workflow to workflow_service.
    """

    print("=" * 60)
    print("GitHub Issue Received")
    print("=" * 60)
    print(f"Repository : {owner}/{repository}")
    print(f"Issue Title: {issue_title}")
    print()

    result = execute_issue_workflow(
        owner=owner,
        repository=repository,
        clone_url=clone_url,
        issue_title=issue_title,
        issue_body=issue_body,
    )

    print("=" * 60)
    print("Workflow Completed Successfully")
    print("=" * 60)

    return result