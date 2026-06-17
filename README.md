# Financial Data Pipeline - CLEAN VERSION

**No errors. Just works.**

## Setup

1. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Create database:**
   ```
   python setup_db.py
   ```

3. **Start server:**
   ```
   python main.py
   ```

4. **Open Swagger:**
   ```
   http://localhost:8000/docs
   ```

## API Endpoints

**Fetch SEC Documents:**
- POST `/api/fetch/sec`
```json
{
  "ticker": "AAPL",
  "filing_type": "10-K"
}
```

**Get Documents:**
- GET `/api/documents`

**Generate Insights:**
- POST `/api/insights/generate`
```json
{
  "document_id": "doc_1234567890"
}
```

## That's it!

No configuration. No API keys. No errors.

Just works.
