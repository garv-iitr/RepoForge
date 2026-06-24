# RepoForge

## Overview

Jumping into a massive, unfamiliar codebase can be overwhelming. RepoForge solves this by transforming local Git repositories into interactive, visual architecture maps. By automatically parsing folder structures, extracting inter-file dependencies, and calculating code complexity metrics, RepoForge provides an intuitive bird's-eye view of your project. Whether you are onboarding a new hire, planning a massive refactor, or untangling legacy code, RepoForge makes system comprehension immediate and actionable.

## Codebase Analyzer

This  is the Python/FastAPI **backend** for RepoForge Project.

### Tech Stack

* **Framework:** FastAPI
* **Server:** Uvicorn
* **Language:** Python 3.14.6
* **AI SDK:** `google-genai` (Google Gemini)
* **Database:** SQLite (Built-in)

## 📂 Project Structure

```text
api/
├── app/
│   ├── __init__.py      # Package identifier
│   ├── main.py          # FastAPI application and routes
│   ├── scanner.py       # Directory traversal and AST parsing logic
│   └── ai_handler.py    # Gemini AI integration and SQLite caching
├── .env                 # Environment variables (DO NOT COMMIT)
├── .gitignore           # Ignored files
├── requirements.txt     # Python dependencies
└── README.md            # You are here!
```

### Setup and Installation

Follow these steps to run the backend server on your local machine.

**1. Create a Virtual Environment**
Open your terminal inside the project folder and run:
`python -m venv venv`

**2. Activate the Virtual Environment**

* **Windows:** `venv\Scripts\activate`
* **Mac/Linux:** `source venv/bin/activate`

**3. Install Dependencies**
`pip install -r requirements.txt`

### Running the server

Start the local server with hot-reloading enabled:
`uvicorn main:app --reload`

The server will be available at: `http://127.0.0.1:8000`
