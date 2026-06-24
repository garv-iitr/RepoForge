import sqlite3
import hashlib
import os
from pathlib import Path

# --- NEW IMPORTS FOR AI ---
from google import genai
from dotenv import load_dotenv

# Load the secret API key from the .env file
load_dotenv()

# Initialize the new GenAI client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

DB_PATH = "ai_cache.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS summaries (
            file_hash TEXT PRIMARY KEY,
            summary TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_file_hash(content: str) -> str:
    return hashlib.sha256(content.encode('utf-8')).hexdigest()

# --- THE REAL AI FUNCTION ---
def call_ai_api(file_content: str, file_name: str) -> str:
    """Sends the code to Google Gemini for a plain-English summary."""
    try:
        prompt = f"""
        You are a senior developer helping a junior developer understand a codebase.
        Explain what the following file ({file_name}) does in 2 or 3 simple, plain-English sentences.
        Ignore boilerplate, focus on the core purpose.
        
        CODE:
        {file_content}
        """
        
        # We use the new client.models.generate_content method
        response = client.models.generate_content(
            model='gemini-1.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"AI Error: {str(e)}"

def get_summary(file_path: str) -> str:
    init_db()
    path = Path(file_path)
    
    if not path.exists() or not path.is_file():
        return "Error: File not found."
        
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"
        
    file_hash = get_file_hash(content)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT summary FROM summaries WHERE file_hash = ?', (file_hash,))
    row = cursor.fetchone()
    
    if row:
        conn.close()
        return "[CACHED] " + row[0]
        
    # Pass both the content AND the file name to give the AI more context
    summary = call_ai_api(content, path.name)
    
    cursor.execute('INSERT INTO summaries (file_hash, summary) VALUES (?, ?)', (file_hash, summary))
    conn.commit()
    conn.close()
    
    return "[NEW] " + summary