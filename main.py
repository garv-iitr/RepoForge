from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware()(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")

def read_root():
    return {"message": "Hello from the Windows Backend!"}

@app.get("/api/graph")
def get_mock_graph():
    return