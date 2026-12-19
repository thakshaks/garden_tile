from fastapi import FastAPI
from vision import router

app = FastAPI(title="plant_doctor")
app.include_router(router)


@app.get("/health/")
def health():
    return {"service": "plant_doctor", "ready": True}
