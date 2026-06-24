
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
│   ├── main.py          
│   ├── scanner.py       
│   └── ai_handler.py    
├── .env                 
├── .gitignore           
├── requirements.txt     
└── README.md            
```

## Setup and Installation

Follow these steps to run the backend server on your local machine.

1. **Create a Virtual Environment**
Open your terminal inside the project folder and run:
`python -m venv venv`

2. **Activate the Virtual Environment**

   * *Windows:* `venv\Scripts\activate`
   * *Mac/Linux:* `source venv/bin/activate`

3. **Install Dependencies**
`pip install -r requirements.txt`

## Running the server

Start the local server with hot-reloading enabled:
`uvicorn main:app --reload`

The server will be available at: `http://127.0.0.1:8000`
