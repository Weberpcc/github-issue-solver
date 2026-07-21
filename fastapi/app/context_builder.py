from typing import Dict, List


def build_repository_context(
    issue_title: str,
    issue_body: str,
    repo_name: str,
    relevant_files: List[str],
    file_contents: Dict[str, str],
) -> str:
    """
    Builds a formatted repository context for the LLM.

    Returns:
        A single formatted string containing:
        - Issue information
        - Repository information
        - Relevant files
        - File contents
    """

    sections = []

    sections.append("=" * 60)
    sections.append("GITHUB ISSUE")
    sections.append("=" * 60)

    sections.append(f"Title:\n{issue_title}\n")
    sections.append(f"Description:\n{issue_body}\n")

    sections.append("=" * 60)
    sections.append("REPOSITORY")
    sections.append("=" * 60)

    sections.append(f"Repository Name:\n{repo_name}\n")

    sections.append("=" * 60)
    sections.append("RELEVANT FILES")
    sections.append("=" * 60)

    for file in relevant_files:
        sections.append(file)

    sections.append("")

    sections.append("=" * 60)
    sections.append("FILE CONTENTS")
    sections.append("=" * 60)

    for filename, content in file_contents.items():

        sections.append(f"\nFILE: {filename}")
        sections.append("-" * 60)

        sections.append(content)

        sections.append("")

    return "\n".join(sections)