from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import sqlite3
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class DocumentCreate(BaseModel):
    title: str
    content: str
    source: str
    ticker: Optional[str] = None
    docType: Optional[str] = None

def get_db():
    conn = sqlite3.connect("financial_pipeline.db")
    conn.row_factory = sqlite3.Row
    return conn

@router.post("/documents")
async def create_document(doc: DocumentCreate):
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        doc_id = f"doc_{int(datetime.now().timestamp() * 1000)}"
        now = datetime.now().isoformat()
        
        cursor.execute("""
            INSERT INTO Document (id, title, content, source, ticker, docType, createdAt, userId)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (doc_id, doc.title, doc.content, doc.source, doc.ticker, doc.docType, now, "user1"))
        
        conn.commit()
        conn.close()
        
        return {"status": "success", "id": doc_id, "title": doc.title}
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents")
async def list_documents(skip: int = Query(0), limit: int = Query(10)):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Document LIMIT ? OFFSET ?", (limit, skip))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{doc_id}")
async def get_document(doc_id: str):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Document WHERE id = ?", (doc_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            raise HTTPException(status_code=404, detail="Not found")
        return dict(row)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
