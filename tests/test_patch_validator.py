from app.patch_models import PatchChange, PatchResponse
from app.patch_validator import validate_patch


def main():
    patch = PatchResponse(
        summary="Test patch validation",
        changes=[
            PatchChange(
                file="README.md",
                reason="Validator test",
                content="# Updated README\n\nThis is a validator test.",
            )
        ],
    )

    validated_patch = validate_patch(
        patch=patch,
        repository_path="/app",
    )

    print("Patch validation successful.\n")
    print(validated_patch.model_dump_json(indent=2))


if __name__ == "__main__":
    main()