from app.llm_service import analyze_text
from app.git_service import clone_repository


def analyze_github_issue(
    title: str,
    body: str,
    clone_url: str,
    repo_name: str
):
    """
    Analyze a GitHub issue using the LLM and clone the repository.

    Args:
        title: GitHub issue title
        body: GitHub issue description
        clone_url: Repository clone URL
        repo_name: Repository name

    Returns:
        Dictionary containing:
        - AI analysis
        - Local repository path
    """

    prompt = f"""
You are a senior software engineer.

Analyze the following GitHub issue.

Title:
{title}

Description:
{body}

Return:

1. Short Summary
2. Difficulty (Easy/Medium/Hard)
3. Possible affected files
4. Step-by-step implementation plan
"""

    # Step 1: Analyze the issue
    analysis = analyze_text(prompt)

    # Step 2: Clone the repository
    repo_path = clone_repository(
        clone_url=clone_url,
        repo_name=repo_name
    )

    # Step 3: Return both results
    return {
        "analysis": analysis,
        "repository_path": str(repo_path)
    }