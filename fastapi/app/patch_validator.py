from pathlib import Path

from app.patch_models import PatchResponse


def validate_patch(
    patch: PatchResponse,
    repository_path: str,
) -> PatchResponse:
    """
    Validates a generated patch before it is applied.

    Validation Rules:
    - No duplicate file modifications.
    - File paths must be repository-relative.
    - Absolute paths are not allowed.
    - Path traversal ('..') is not allowed.
    - All files must remain inside the cloned repository.
    - File content cannot be empty.

    Returns:
        The validated PatchResponse.

    Raises:
        ValueError:
            If the patch violates any validation rule.
    """

    repository_root = Path(repository_path).resolve()

    seen_files: set[str] = set()

    for change in patch.changes:
        file_path = Path(change.file)

        # Reject empty file paths
        if not change.file.strip():
            raise ValueError("Patch contains an empty file path.")

        # Reject absolute paths
        if file_path.is_absolute():
            raise ValueError(
                f"Absolute paths are not allowed: {change.file}"
            )

        # Reject path traversal
        if ".." in file_path.parts:
            raise ValueError(
                f"Path traversal detected: {change.file}"
            )

        # Reject duplicate file modifications
        if change.file in seen_files:
            raise ValueError(
                f"Duplicate modification detected for: {change.file}"
            )

        seen_files.add(change.file)

        # Reject empty file contents
        if not change.content.strip():
            raise ValueError(
                f"Generated content is empty for: {change.file}"
            )

        # Ensure the resolved path remains inside the repository
        target_file = (repository_root / file_path).resolve()

        try:
            target_file.relative_to(repository_root)
        except ValueError:
            raise ValueError(
                f"File escapes repository boundary: {change.file}"
            )

    return patch