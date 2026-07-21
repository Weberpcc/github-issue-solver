import json
import os

from openai import OpenAI

from app.patch_models import PatchResponse
from app.prompt_builder import build_patch_prompt

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

MODEL = os.getenv("LLM_MODEL")


def analyze_text(prompt: str) -> str:
    """
    Sends a prompt to the LLM and returns the response.
    """

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print(f"LLM Error: {e}")
        raise


def select_relevant_files(
    issue_title: str,
    issue_body: str,
    repository_files: list[str],
) -> list[str]:
    """
    Uses the LLM to determine which repository files
    are most relevant to the GitHub issue.

    Returns:
        List[str] -> relevant file paths
    """

    prompt = f"""
You are an expert software engineer.

A GitHub issue has been reported.

Issue Title:
{issue_title}

Issue Description:
{issue_body}

Repository Files:
{chr(10).join(repository_files)}

Your task:

Select ONLY the files that are most relevant for solving this issue.

Rules:
- Return ONLY a JSON array.
- Do NOT explain your reasoning.
- Do NOT include markdown.
- Do NOT include files that are clearly unrelated.
- Return at most 10 files.

Example:

[
  "src/App.jsx",
  "src/context/ThemeContext.js",
  "src/components/ThemeToggle.jsx"
]
"""

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        content = response.choices[0].message.content.strip()

        return json.loads(content)

    except Exception as e:
        print(f"Relevant File Selection Error: {e}")
        raise


def generate_patch(repository_context: str) -> PatchResponse:
    """
    Generates a structured code patch for the GitHub issue.

    The LLM is instructed to return JSON matching the PatchResponse schema.
    The returned JSON is validated before being returned to the caller.

    Returns:
        PatchResponse
    """

    prompt = build_patch_prompt(repository_context)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        content = response.choices[0].message.content.strip()

        patch = PatchResponse.model_validate_json(content)

        return patch

    except Exception as e:
        print(f"Patch Generation Error: {e}")
        raise