"""
thalamus.py — AI file summarization with SQLite cache.

Changes from v1:
- init_db() is separate; called once at startup via FastAPI lifespan, not per request.
- _db() context manager: connection always closes, even on exceptions.
- get_summary() returns a dict {summary, cached, error} instead of a prefixed string.
  Frontend can now show a cache badge without parsing magic string prefixes.
- INSERT OR REPLACE instead of INSERT to handle hash collisions gracefully.
"""

import hashlib
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

DB_PATH = "memories.db"

MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024

SUPPORTED_EXTS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".java",
    ".cpp",
    ".c",
    ".h",
    ".md",
    ".txt",
}


def init_db() -> None:
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS summaries (
                file_hash  TEXT PRIMARY KEY,
                summary    TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def call_groq(content: str, filename: str) -> str:
    prompt = (
        f"You are a code explainer inside a developer tool.\n"
        f"File: '{filename}'\n\n"
        f"CODE:\n{content}\n\n"
        "In 2-3 sentences explain: what this file does, how it does it, "
        "and when it is called. Write for a developer who is new to this "
        "codebase. No preamble, no jargon."
    )
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.1-8b-instant",
        temperature=0.3,
    )
    return response.choices[0].message.content


def get_summary(file_path: str) -> dict:
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        return {"summary": None, "cached": False, "error": "File not found"}

    if path.suffix not in SUPPORTED_EXTS:
        return {
            "summary": None,
            "cached": False,
            "error": f"Unsupported type: {path.suffix}",
        }

    if path.stat().st_size > MAX_FILE_SIZE_BYTES:
        return {"summary": None, "cached": False, "error": "File exceeds 5 MB limit"}

    try:
        content = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as e:
        return {"summary": None, "cached": False, "error": f"Read error: {e}"}

    h = hash(content)

    with db() as conn:
        row = conn.execute(
            "SELECT summary FROM summaries WHERE file_hash = ?", (h,)
        ).fetchone()

    if row:
        return {"summary": row["summary"], "cached": True, "error": None}

    try:
        summary = call_groq(content, path.name)
    except Exception as exc:
        return {"summary": None, "cached": False, "error": f"Gemini error: {exc}"}

    with db() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO summaries (file_hash, summary) VALUES (?, ?)",
            (h, summary),
        )

    return {"summary": summary, "cached": False, "error": None}
