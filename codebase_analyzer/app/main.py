from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

# Import our custom modules
from app.scanner import scan_directory
from app.ai_handler import get_summary

app = FastAPI()

# Allow the frontend to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Define the Request Body ---
class SummaryRequest(BaseModel):
    file_path: str

# --- API Endpoints ---
@app.get("/")
def read_root():
    return {"message": "RepoForge Backend is running!"}

@app.get("/api/graph")
def get_real_graph():
    """
    Returns the real JSON graph of the folder where the server is running.
    """
    current_folder = os.getcwd() 
    graph_data = scan_directory(current_folder)
    return graph_data

@app.post("/api/summary")
def get_file_summary(request: SummaryRequest):
    """
    Accepts a file path and returns the AI summary, utilizing the local cache.
    """
    summary = get_summary(request.file_path)
    return {"summary": summary}