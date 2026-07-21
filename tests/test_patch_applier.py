from pathlib import Path

from app.patch_applier import apply_patch
from app.patch_models import PatchChange, PatchResponse


def main():
    repo = Path("/tmp/test_repo")
    repo.mkdir(parents=True, exist_ok=True)

    patch = PatchResponse(
        summary="Create README",
        changes=[
            PatchChange(
                file="README.md",
                reason="Testing",
                content="# Hello\nThis is a test.",
            )
        ],
    )

    modified = apply_patch(
        patch,
        str(repo),
    )

    print(modified)


if __name__ == "__main__":
    main()