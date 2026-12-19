from fastapi import FastAPI

app = FastAPI(title="recommendations")


@app.get("/health/")
def health():
    return {"service": "recommendations", "ready": True}
