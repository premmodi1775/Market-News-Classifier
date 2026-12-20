# Market News Classifier

## Project Description
Market News Classifier is a Python application that classifies business news into categories using keyword-based classification.

## Features
- Classifies news into Funding, Hiring, Expansion, Partnerships, and Other.
- Stores classified news in an SQLite database.
- Maintains audit logs.
- Generates CSV, Excel, and PDF reports.
- Provides a REST API using FastAPI.
- Includes automated tests using pytest.

## Technologies Used
- Python
- SQLite
- Pandas
- FastAPI
- Uvicorn
- ReportLab
- Pytest

## How to Run

1. Activate the virtual environment.
2. Install dependencies.
3. Run the application:

   `python main.py`

4. Start the API:

   `uvicorn api.main:app --reload`

5. Open `http://127.0.0.1:8000/docs` to test the API.

## Run Tests

`python -m pytest -v`
