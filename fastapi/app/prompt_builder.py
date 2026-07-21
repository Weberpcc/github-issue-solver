import json

from app.patch_models import PatchResponse


def build_patch_prompt(repository_context: str) -> str:
    """
    Builds the complete prompt for the LLM.

    The prompt includes:
    - Instructions for the autonomous coding agent
    - The required PatchResponse JSON schema
    - The formatted repository context

    The model is expected to return ONLY valid JSON that conforms
    to the PatchResponse schema.
    """

    schema = json.dumps(
        PatchResponse.model_json_schema(),
        indent=2,
    )

    prompt = f"""
You are an autonomous software engineering agent.

Your task is to resolve the provided GitHub issue by modifying the repository.

IMPORTANT RULES:

1. Return ONLY valid JSON.
2. Your response must begin with '{{'.
3. Your response must end with '}}'.
4. Do NOT include markdown.
5. Do NOT include code fences.
6. Do NOT include explanations.
7. Do NOT include comments.
8. Do NOT omit required fields.
9. Modify only files that are necessary.
10. Preserve existing code that does not require modification.
11. All file paths must be repository-relative.
12. Every modified file must contain its COMPLETE updated contents.
13. Do not reference files that are not present in the repository context unless creating a new file is absolutely necessary.
14. Before returning your response, verify that it is valid JSON and conforms to the required schema.

Required JSON Schema:

{schema}

Repository Context:

{repository_context}
"""

    return prompt.strip()