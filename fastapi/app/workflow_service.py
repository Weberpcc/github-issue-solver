from app.context_builder import build_repository_context
from app.git_operations import perform_git_operations
from app.git_service import (
    clone_repository,
    list_repository_files,
    read_repository_files,
)
from app.llm_service import (
    analyze_text,
    generate_patch,
    select_relevant_files,
)
from app.patch_applier import apply_patch
from app.patch_validator import validate_patch
from app.workflow_models import (
    GitOperationResult,
    WorkflowResult,
)


def execute_issue_workflow(
    owner: str,
    repository: str,
    clone_url: str,
    issue_title: str,
    issue_body: str,
) -> WorkflowResult:
    """
    Executes the complete GitHub Issue Solver workflow.

    Workflow:
        1. Analyze the issue.
        2. Clone the repository.
        3. List repository files.
        4. Select relevant files.
        5. Read relevant files.
        6. Build repository context.
        7. Generate AI patch.
        8. Validate patch.
        9. Apply patch.
        10. Commit and push changes.
        11. Return workflow result.
    """

    print("=" * 60)
    print("Starting GitHub Issue Solver Workflow")
    print("=" * 60)

    # --------------------------------------------------
    # Step 1 - Analyze Issue
    # --------------------------------------------------

    analysis_prompt = f"""
You are an expert software engineer.

Analyze the following GitHub issue.

Title:
{issue_title}

Description:
{issue_body}

Provide a concise technical analysis describing:

- probable cause
- affected area
- possible solution
"""

    analysis = analyze_text(analysis_prompt)

    print("✓ Issue analyzed")

    # --------------------------------------------------
    # Step 2 - Clone Repository
    # --------------------------------------------------

    repository_path = clone_repository(
        clone_url=clone_url,
        owner=owner,
        repository=repository,
    )

    print("✓ Repository cloned")

    # --------------------------------------------------
    # Step 3 - List Repository Files
    # --------------------------------------------------

    repository_files = list_repository_files(repository_path)

    print(f"✓ Indexed {len(repository_files)} files")

    # --------------------------------------------------
    # Step 4 - AI File Selection
    # --------------------------------------------------

    relevant_files = select_relevant_files(
        issue_title=issue_title,
        issue_body=issue_body,
        repository_files=repository_files,
    )

    print(f"✓ Selected {len(relevant_files)} relevant files")

    # --------------------------------------------------
    # Step 5 - Read Relevant Files
    # --------------------------------------------------

    file_contents = read_repository_files(
        repository_path=repository_path,
        files=relevant_files,
    )

    print("✓ Repository files loaded")

    # --------------------------------------------------
    # Step 6 - Build Repository Context
    # --------------------------------------------------

    repository_context = build_repository_context(
        issue_title=issue_title,
        issue_body=issue_body,
        analysis=analysis,
        file_contents=file_contents,
    )

    print("✓ Repository context created")

    # --------------------------------------------------
    # Step 7 - Generate Patch
    # --------------------------------------------------

    patch = generate_patch(repository_context)

    print(f"✓ Patch generated ({len(patch.changes)} file(s))")

    # --------------------------------------------------
    # Step 8 - Validate Patch
    # --------------------------------------------------

    validated_patch = validate_patch(
        patch=patch,
        repository_path=str(repository_path),
    )

    print("✓ Patch validated")

    # --------------------------------------------------
    # Step 9 - Apply Patch
    # --------------------------------------------------

    modified_files = apply_patch(
        patch=validated_patch,
        repository_path=str(repository_path),
    )

    print(f"✓ Applied changes to {len(modified_files)} file(s)")

    # --------------------------------------------------
    # Step 10 - Git Operations
    # --------------------------------------------------

    branch_name = (
        "ai-fix-"
        + repository.replace("_", "-").replace(" ", "-").lower()
    )

    commit_message = patch.summary

    git_result = perform_git_operations(
        repository_path=str(repository_path),
        branch_name=branch_name,
        commit_message=commit_message,
    )

    print("✓ Git operations completed")

    # --------------------------------------------------
    # Step 11 - Return Result
    # --------------------------------------------------

    return WorkflowResult(
        analysis=analysis,
        repository_path=str(repository_path),
        repository_context=repository_context,
        repository_files=repository_files,
        relevant_files=relevant_files,
        modified_files=modified_files,
        patch=validated_patch,
        git=GitOperationResult(
            branch=git_result["branch"],
            commit=git_result["commit"],
            pushed=git_result["pushed"],
            message=git_result["message"],
        ),
    )