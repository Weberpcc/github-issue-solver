from pathlib import Path

from app.patch_models import PatchResponse


def apply_patch(
    patch: PatchResponse,
    repository_path: str,
) -> list[str]:
    """
    Applies a validated patch to the cloned repository.

    Responsibilities:
    - Create parent directories if needed.
    - Write updated file contents.
    - Return the list of modified files.

    Assumes the patch has already been validated.
    """

    repository_root = Path(repository_path).resolve()

    modified_files = []

    for change in patch.changes:
        target_file = repository_root / change.file

        target_file.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        target_file.write_text(
            change.content,
            encoding="utf-8",
        )

        modified_files.append(change.file)

        print(f"Updated: {change.file}")

    return modified_files