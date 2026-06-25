from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

from pathlib import Path

from app import chaanbin, get_summary

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScanRequest(BaseModel):
    directory_path: str


class SummaryRequest(BaseModel):
    file_path: str


@app.get("/")
def universe():
    return {"status": "success", "message": "RepoForge API is running!"}


def fake(path_str: str) -> Path:
    given = Path(path_str).resolve()
    if not given.exists():
        raise HTTPException(status_code=404, detail="Directory not found.")
    if not given.is_dir():
        raise HTTPException(status_code=400, detail="Path is not a directory.")
    return given


@app.post("/api/graph")
def birth(request: ScanRequest):
    real = fake(request.directory_path)
    body = chaanbin(str(real))
    return body


@app.post("/api/summary")
def prospectus(request: SummaryRequest):
    summary = get_summary(request.file_path)
    return {"summary": summary}
