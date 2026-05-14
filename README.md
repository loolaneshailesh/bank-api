&#x20;Bank Account API



A REST API built with FastAPI and SQLite for managing bank accounts.

&#x20;Setup Instructions



2\. Create virtual environment

&#x20;  python -m venv venv



3\. Activate virtual environment

&#x20;  venv\\Scripts\\activate



4\. Install dependencies

&#x20;  pip install -r requirements.txt



5\. Run the server

&#x20;  uvicorn main:app --reload



6\. Open browser and visit

&#x20;  http://localhost:8000/docs



&#x20;API Endpoints



1\. Create Bank Account

\- Method: POST

\- URL: /accounts

\- Body: account\_holder\_name, opening\_balance



&#x20;2. Get Account by ID

\- Method: GET

\- URL: /accounts/{account\_id}

\- Returns 404 if account not found



&#x20;3. Get All Accounts

\- Method: GET

\- URL: /accounts

\- Query Parameters: min\_balance, max\_balance



Features

\- SQLite database for data storage

\- Pydantic models for request validation

\- HTTPException for error handling

\- Optional query parameters for filtering accounts

\- Auto-generated account IDs

