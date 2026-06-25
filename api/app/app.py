from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.parser import scan_directory
from app.summarizer import get_summary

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
def health_check():
    return {"status": "success", "message": "RepoForge API is running!"}

@app.post("/api/graph")
def get_architecture_graph(request: ScanRequest):
    graph_data = scan_directory(request.directory_path)
    return graph_data

@app.post("/api/summary")
def get_file_summary(request: SummaryRequest):
    summary = get_summary(request.file_path)
    return {"summary": summary}