import os
from typing import Any, Dict, List, Optional

import requests

GITHUB_API_BASE = "https://api.github.com"


def get_headers() -> Dict[str, str]:
    token = os.getenv("GITHUB_TOKEN")

    if not token:
        raise RuntimeError("GITHUB_TOKEN environment variable is not set.")

    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def github_request(
    method: str,
    endpoint: str,
    **kwargs,
) -> Any:
    url = f"{GITHUB_API_BASE}{endpoint}"

    response = requests.request(
        method,
        url,
        headers=get_headers(),
        **kwargs,
    )

    if response.ok:
        if response.text:
            return response.json()
        return None

    status = response.status_code

    try:
        error = response.json()
        message = error.get("message", "Unknown GitHub API error")
    except Exception:
        message = response.text

    if status == 401:
        raise RuntimeError("GitHub authentication failed.")

    if status == 403:
        raise RuntimeError("GitHub API rate limit exceeded or access denied.")

    if status == 404:
        raise RuntimeError("Repository or resource not found.")

    if status == 422:
        raise RuntimeError(f"GitHub validation failed: {message}")

    raise RuntimeError(
        f"GitHub API Error ({status}): {message}"
    )


def get_repository(
    owner: str,
    repository: str,
) -> Dict[str, Any]:
    return github_request(
        "GET",
        f"/repos/{owner}/{repository}",
    )


def list_pull_requests(
    owner: str,
    repository: str,
    state: str = "open",
) -> List[Dict[str, Any]]:
    return github_request(
        "GET",
        f"/repos/{owner}/{repository}/pulls",
        params={
            "state": state,
        },
    )


def find_pull_request_by_branch(
    owner: str,
    repository: str,
    head_branch: str,
) -> Optional[Dict[str, Any]]:
    """
    Returns an existing PR if one already exists
    for the given source branch.
    """

    pulls = list_pull_requests(
        owner,
        repository,
        state="open",
    )

    for pr in pulls:
        if pr["head"]["ref"] == head_branch:
            return pr

    return None


def create_pull_request(
    owner: str,
    repository: str,
    title: str,
    body: str,
    head_branch: str,
    base_branch: str = "main",
    draft: bool = False,
) -> dict:

    existing = find_pull_request_by_branch(
        owner=owner,
        repository=repository,
        head_branch=head_branch,
    )

    if existing:
        print("Pull Request already exists.")

        return {
            "created": False,
            "pull_request": existing,
        }

    payload = {
        "title": title,
        "body": body,
        "head": head_branch,
        "base": base_branch,
        "draft": draft,
    }

    pr = github_request(
        "POST",
        f"/repos/{owner}/{repository}/pulls",
        json=payload,
    )

    print("Pull Request created.")

    return {
        "created": True,
        "pull_request": pr,
    }