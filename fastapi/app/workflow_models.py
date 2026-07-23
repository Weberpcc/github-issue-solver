from pydantic import BaseModel

from app.patch_models import PatchResponse


class GitOperationResult(BaseModel):
    """
    Result returned after Git operations.
    """

    branch: str | None
    commit: str | None
    pushed: bool
    message: str


class PullRequestResult(BaseModel):
    """
    Result returned after GitHub Pull Request operations.
    """

    created: bool
    number: int | None
    url: str | None
    title: str | None
    existing: bool


class WorkflowResult(BaseModel):
    """
    Complete workflow execution result.
    """

    analysis: str

    repository_path: str
    repository_context: str

    repository_files: list[str]
    relevant_files: list[str]
    modified_files: list[str]

    patch: PatchResponse

    git: GitOperationResult

    pull_request: PullRequestResult