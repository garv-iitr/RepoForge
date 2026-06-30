from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.senses import traversed
from app.thalamus import summarized, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()   
    yield


app = FastAPI(title="RepoForge API", lifespan=lifespan)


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
def root():
    return {"status": "ok", "message": "RepoForge API is running"}


@app.post("/api/graph")
def get_graph(request: ScanRequest):
    path = Path(request.directory_path).resolve()
    if not path.exists():
        raise HTTPException(status_code=404, detail="Directory not found")
    if not path.is_dir():
        raise HTTPException(status_code=400, detail="Path is not a directory")
    return traversed(str(path))


@app.post("/api/summary")
def summary(request: SummaryRequest):
    result = summarized(request.file_path)
    if result["error"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return result