"""
AI Summarization 

This part of api sends the files to Google Gemini via API for summarizing the file,
It uses SQlLite to check whether the file summary is already cached in memory.
We currently have put limits upto 5 mB of file so to prevent massive API tokens usage in Gemini
"""

import sqlite3
import hashlib
import os
from pathlib import Path
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

DB_PATH = "ai_cache.db"

SUPPORTED_EXTS = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".c", ".h", ".md", ".txt"}
MAX_FILE_SIZE_BYTES = 5* 1024 *1024  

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

def call_ai_api(file_content: str, file_name: str) -> str:
    try:
        prompt = f"""
        You are a helpful code explainer. 
        A developer just opened the file '{file_name}' for the first time and needs to instantly understand what it does.
    
        CODE:
        {file_content}

        In exactly 2-3 sentences, explain:
        1. What this file's job is in one line
        2. How it does it (what it actually does internally)
        3. Who uses it / when it gets called

        Rules:
        - Write like you're explaining to a smart non-coder
        - No jargon, no buzzwords
        - Do NOT mention the language, syntax, or boilerplate
        - Start directly with what it does, no preamble
        """
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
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
        
    if path.suffix not in SUPPORTED_EXTS:
        return f" AI skipped: '{path.suffix}' files are not supported for summarization."
        
    if path.stat().st_size > MAX_FILE_SIZE_BYTES:
        return "AI skipped: File is too large. We restrict summaries to files under 50KB to save API quota."
        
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
        return "[Cached] " + row[0]
        
    summary = call_ai_api(content, path.name)
    
    if summary.startswith("AI Error:"):
        conn.close()
        return summary 
        
    cursor.execute('INSERT INTO summaries (file_hash, summary) VALUES (?, ?)', (file_hash, summary))
    conn.commit()
    conn.close()
    
    return "[New] " + summary