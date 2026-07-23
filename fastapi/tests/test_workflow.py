from app.workflow_service import execute_issue_workflow


def main():
    result = execute_issue_workflow(
        owner="Weberpcc",
        repository="github-issue-solver",
        clone_url="https://github.com/Weberpcc/github-issue-solver.git",
        issue_title="README contains a typo",
        issue_body="""
The README has a spelling mistake.

Please fix the typo and update the documentation.
""",
    )

    print("\n" + "=" * 60)
    print("WORKFLOW RESULT")
    print("=" * 60)

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()