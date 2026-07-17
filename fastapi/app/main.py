from fastapi import FastAPI, HTTPException, Request, BackgroundTasks
from app.llm_service import analyze_text
from app.github_service import analyze_github_issue

app = FastAPI()


def process_issue(
    action,
    repository,
    owner,
    clone_url,
    issue_number,
    issue_title,
    issue_body,
):
    print("\nBackground task started")

    try:
        print("=" * 60)
        print("GitHub Issue Received")
        print("=" * 60)
        print(f"Action       : {action}")
        print(f"Repository   : {repository}")
        print(f"Owner        : {owner}")
        print(f"Clone URL    : {clone_url}")
        print(f"Issue Number : {issue_number}")
        print(f"Title        : {issue_title}")
        print(f"Body:\n{issue_body}")
        print("=" * 60)

        result = analyze_github_issue(
            title=issue_title,
            body=issue_body,
            clone_url=clone_url,
            repo_name=repository.split("/")[-1],
        )

        print("\nAI Analysis")
        print("=" * 60)
        print(result["analysis"])
        print("=" * 60)

        print("\nRepository Cloned Successfully")
        print("=" * 60)
        print(f"Repository Path: {result['repository_path']}")
        print("=" * 60)

    except Exception:
        import traceback

        print("\nERROR IN BACKGROUND TASK")
        print("=" * 60)
        traceback.print_exc()
        print("=" * 60)


@app.post("/github/webhook")
async def github_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
):
    payload = await request.json()

    action = payload.get("action")

    repository = payload["repository"]["full_name"]
    owner = payload["repository"]["owner"]["login"]
    clone_url = payload["repository"]["clone_url"]

    issue_number = payload["issue"]["number"]
    issue_title = payload["issue"]["title"]
    issue_body = payload["issue"]["body"]

    print("Webhook received")

    background_tasks.add_task(
        process_issue,
        action,
        repository,
        owner,
        clone_url,
        issue_number,
        issue_title,
        issue_body,
    )

    print("Returning response to GitHub")

    return {
        "status": "accepted"
    }


@app.get("/health/llm")
def test_llm():
    try:
        response = analyze_text("Say hello in one sentence.")
        return {
            "status": "healthy",
            "provider": "OpenRouter",
            "model": "poolside/laguna-m.1:free",
            "response": response
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def root():
    return {
        "project": "GitHub Issue Solver Agent",
        "status": "running"
    }