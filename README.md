\# Financial Data Pipeline



A full-stack web application for AI-powered financial insights from SEC filings and news.



\## Setup



\### Backend Setup



1\. Navigate to backend folder:

```bash

cd "D:\\Gaurav documents\\financial-pipeline-clean"

```



2\. Install Python dependencies:

```bash

pip install -r requirements.txt

```



3\. Create database:

```bash

python setup\_db.py

```



4\. Start backend server:

```bash

python main.py

```



Backend runs on http://localhost:8000



\### Frontend Setup



1\. Navigate to frontend folder:

```bash

cd Documents\\financial-pipeline-frontend

```



2\. Install Node dependencies:

```bash

npm install

```



3\. Start React app:

```bash

npm start

```



Frontend runs on http://localhost:3000



\## Usage



1\. Make sure both backend and frontend are running

2\. Go to http://localhost:3000

3\. Enter a ticker (AAPL, TSLA, MSFT)

4\. Click "Fetch Document"

5\. Documents appear in the list

6\. Click "Generate Insights" to see analysis



\## API Endpoints



\- POST /api/fetch/sec - Fetch SEC documents

\- GET /api/documents - List all documents

\- POST /api/insights/generate - Generate insights



\## Tech Stack



Backend: FastAPI, Python, SQLite

Frontend: React, JavaScript, Axios



\## Author



Gaurav Durgude

