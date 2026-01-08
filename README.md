
GitHub Repository Tracker API
📌 Problem Statement

Build a backend service that accepts a GitHub repository URL, fetches repository details using the GitHub API, stores them in a PostgreSQL database, and exposes CRUD APIs to manage the stored repositories.

🛠 Tech Stack

Backend Framework: FastAPI
Database: PostgreSQL
ORM: SQLAlchemy
Validation: Pydantic
HTTP Client: Requests
API Testing: Swagger UI
Testing Framework: Pytest

📂 Project Structure
github-repo-tracker/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── github_service.py
│   └── routers/
│       └── repos.py
│
├── app/tests/
│   ├── conftest.py
│   └── test_repos.py
│
├── requirements.txt
├── .env.example
├── pytest.ini
└── README.md

🧠 Solution Approach

User sends a GitHub repository URL

Backend validates the URL

GitHub API is called to fetch repository details

Data is stored in PostgreSQL

CRUD operations are exposed via REST APIs

APIs are tested using Swagger UI and pytest

🗄 Database Schema

Table: repositories

id – Integer – Primary key

repo_name – String – Repository name

owner – String – Repository owner

stars – Integer – Star count

description – Text – Repository description

🌐 API Endpoints
Create Repository

POST /repos/

Request body:

{
  "repo_url": "https://github.com/tiangolo/fastapi"
}

Get Repository by ID

GET /repos/{id}

Update Repository

PUT /repos/{id}

Request body:

{
  "stars": 100,
  "description": "Updated description"
}

Delete Repository

DELETE /repos/{id}

❗ Error Handling

400 – Invalid GitHub URL

404 – Repository not found

500 – Database error

▶️ How to Run the Project

Clone the repository

Create and activate virtual environment

Install dependencies

Configure PostgreSQL database

Run the application

python -m uvicorn app.main:app


Open Swagger UI:

http://127.0.0.1:8000/docs

🧪 Testing

Automated tests were written using pytest and FastAPI TestClient.

Run tests:

pytest


Test coverage includes:

POST /repos

GET /repos/{id}

PUT /repos/{id}

DELETE /repos/{id}

📌 Assumptions

Only public GitHub repositories are supported

Authentication is not required

GitHub API rate limits are not exceeded

✅ Task Status

✔ All CRUD APIs implemented
✔ GitHub API integration completed
✔ PostgreSQL persistence working
✔ Swagger UI testing done
✔ Automated tests implemented using pytest

## 🧩 Design Decisions

- **FastAPI** was chosen because it provides high performance, automatic API documentation (Swagger UI), and built-in request/response validation using Pydantic.
- **PostgreSQL** was selected as the database because it is reliable, widely used in production, and works well with relational data.
- **SQLAlchemy ORM** was used to interact with the database in an object-oriented way instead of writing raw SQL queries.
- The project follows a **modular structure** (routers, schemas, models, CRUD, services) to keep the code clean, maintainable, and easy to extend.
- External GitHub API logic is separated into a **service layer** to keep API routes simple and readable.



## 🚨 Error Handling Strategy

- If the provided GitHub URL is invalid or not a GitHub repository, the API returns a **400 Bad Request** response.
- If the requested repository does not exist in the database, the API returns a **404 Not Found** response.
- Errors from the GitHub API (such as repository not found or API failure) are handled gracefully with meaningful error messages.
- Database-related errors are handled by returning a **500 Internal Server Error** to indicate server-side issues.
- Proper HTTP status codes and clear error messages are used to make debugging easier for API consumers.


👤 Author

Priya
Python & FastAPI Developer

