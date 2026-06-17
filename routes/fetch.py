from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime
import sqlite3
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class FetchRequest(BaseModel):
    ticker: str
    filing_type: str = "10-K"

def get_db():
    conn = sqlite3.connect("financial_pipeline.db")
    conn.row_factory = sqlite3.Row
    return conn

@router.post("/fetch/sec")
async def fetch_sec(req: FetchRequest):
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        doc_id = f"doc_{int(datetime.now().timestamp() * 1000)}"
        now = datetime.now().isoformat()
        content = f"{req.ticker} {req.filing_type} Financial Report"
        
        cursor.execute("""
            INSERT INTO Document (id, title, content, source, ticker, docType, createdAt, userId)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (doc_id, f"{req.ticker} {req.filing_type}", content, "sec", req.ticker, req.filing_type, now, "user1"))
        
        conn.commit()
        conn.close()
        
        return {"status": "success", "id": doc_id, "ticker": req.ticker}
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/fetch/news")
async def fetch_news(req: FetchRequest):
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        doc_id = f"doc_{int(datetime.now().timestamp() * 1000)}"
        now = datetime.now().isoformat()
        
        cursor.execute("""
            INSERT INTO Document (id, title, content, source, createdAt, userId)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (doc_id, f"News: {req.ticker}", f"Latest news about {req.ticker}", "news", now, "user1"))
        
        conn.commit()
        conn.close()
        
        return {"status": "success", "id": doc_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
