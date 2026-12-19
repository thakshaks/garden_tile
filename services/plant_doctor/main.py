from fastapi import FastAPI

app = FastAPI(title="plant_doctor")


@app.get("/health/")
def health():
    return {"service": "plant_doctor", "ready": True}
