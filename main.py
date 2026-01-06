from fastapi import FastAPI
from new_project.web.api.scan import router as scan_router

app = FastAPI(title="CodeGuard API", version="0.1.0")

app.include_router(scan_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
