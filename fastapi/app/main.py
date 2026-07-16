from fastapi import FastAPI, HTTPException
from fastapi import Request
from app.llm_service import analyze_text

app = FastAPI()

@app.post("/github/webhook")
async def github_webhook(request: Request):
    payload = await request.json()

    print(payload)

    return {
        "message": "Webhook received"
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