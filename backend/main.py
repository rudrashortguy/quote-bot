import json, random, sqlite3, os, requests
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
DB = Path("quotes.db")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

QUOTES = [
    "The best way to predict the future is to invent it. – Alan Kay",
    "Simplicity is prerequisite for reliability. – Edsger Dijkstra",
    "Talk is cheap. Show me the code. – Linus Torvalds",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. – Martin Fowler",
    "First solve the problem, then write the code. – John Johnson",
]

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS quotes (id INTEGER PRIMARY KEY, text TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS config (key TEXT PRIMARY KEY, value TEXT)")
    if not conn.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]:
        for q in QUOTES:
            conn.execute("INSERT INTO quotes (text) VALUES (?)", (q,))
    conn.commit(); conn.close()

init_db()

class SendRequest(BaseModel):
    webhook_url: str

def ollama_quote() -> str:
    try:
        r = requests.post(OLLAMA_URL, json={
            "model": "llama3.2", "prompt": "Generate a short inspirational programming quote.",
            "stream": False
        }, timeout=10)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    except Exception:
        return ""

@app.post("/api/quote")
def get_quote():
    text = ollama_quote()
    if not text:
        conn = sqlite3.connect(DB)
        row = conn.execute("SELECT text FROM quotes ORDER BY RANDOM() LIMIT 1").fetchone()
        conn.close()
        text = row[0] if row else QUOTES[0]
    return {"quote": text}

@app.post("/api/send")
def send_quote(body: SendRequest):
    quote = get_quote()
    r = requests.post(body.webhook_url, json={"text": quote["quote"]}, timeout=10)
    r.raise_for_status()
    return {"ok": True}
