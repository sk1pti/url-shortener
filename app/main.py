from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from shortuuid import ShortUUID
import sqlite3

app = FastAPI()
su = ShortUUID()
DB = "urls.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS urls (code TEXT PRIMARY KEY, url TEXT)")
    conn.commit()
    conn.close()

init_db()

class URLRequest(BaseModel):
    url: str

@app.post("/api/shorten")
def shorten(req: URLRequest):
    code = su.random(length=8)
    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO urls (code, url) VALUES (?, ?)", (code, req.url))
    conn.commit()
    conn.close()
    return {"short_code": code, "short_url": f"http://localhost:8000/{code}"}

@app.get("/{code}")
def redirect(code: str):
    conn = sqlite3.connect(DB)
    cur = conn.execute("SELECT url FROM urls WHERE code = ?", (code,))
    row = cur.fetchone()
    conn.close()
    if row:
        return RedirectResponse(row[0])
    raise HTTPException(status_code=404, detail="URL not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
