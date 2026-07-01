
# Codebase Analyzer

This  is the Python/FastAPI **backend** for RepoForge Project.

## Tech Stack

* **Framework:** FastAPI
* **Server:** Uvicorn
* **Language:** Python 3.14.6
* **AI SDK:** `google-genai` (Google Gemini)
* **Database:** SQLite (Built-in)

## Project Structure

```text
api/
├── app/
│   ├── __init__.py      
│   ├── app.py          
│   ├── parser.py       
│   └── summarizer.py    
├── .env                 
├── .gitignore           
├── requirements.txt     
└── README.md            
```

## Setup

1. Open terminal in the `/api` directory.

2. **Create a Virtual Environment**
Open your terminal inside the project folder and run:
`python -m venv venv`

3. **Activate the Virtual Environment**

   * *Windows:* `venv\Scripts\activate`
   * *Mac/Linux:* `source venv/bin/activate`

4. **Install Dependencies**
`pip install -r requirements.txt`

## Running the server

Start the local server with hot-reloading enabled:
`uvicorn app.mind:app --reload`

The server will be available at: `http://127.0.0.1:8000`

## Environment Variables

This project requires a `.env` file in the root of the `/api` directory.

Create a `.env` file and add the following:

```env
GROQ_API_KEY="your_groq_api_key_here"
```

*(Note: A `.env.example` file is provided in the repository for quick setup).*

## API Reference

### 1. Generate Architecture Map

Scans a local repository and returns the nodes and edges required for React Flow.

* **Endpoint:** `POST /api/graph`
* **Query Parameters:**
  * `place` (string, required): The absolute path to the local repository.
* **Example Request:** `GET http://localhost:8000/api/graph?place=C:/projects/RepoForge`
* **Example Response (200 OK):**
  
  ```json
  {
    "nodes": [
      {
          "id": "app/app.py",
          "position": {
            "x": 0,
            "y": 0
            },
          "data": {
            "label": "app.py",
            "loc": 45,
            "dependencies": [
                "contextlib",
                "app",
                "fastapi",
                "pathlib",
                "pydantic"
            ]
          }
        }
      ],
    "edges": [
      {
        "id": "e-app.py-parser.py",
        "source": "app/app.py",
        "target": "app/parser.py"}
    ]
  }
  ```

### 2. Generate File Summary (AI)

Uses Groq to explain the purpose of a specific file.

* **Endpoint:** `POST /api/summary`
* **Body:** `{"file_path": "string"}`
* **Example Response (200 OK):**

  ```json
  {
    "summary": "This file acts as the main FastApi router. It handles CORS middleware and directs traffic to the parser engine."
  }
  ```
  
