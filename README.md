# Task Management API

A simple REST API built using Python, FastAPI, MySQL, and SQLAlchemy to manage daily tasks.

## Features

- Create new tasks
- Retrieve all tasks
- Retrieve a task by ID
- Update existing tasks
- Delete tasks
- Mark tasks as completed
- Filter completed and pending tasks
- Pagination support
- Input validation
- MySQL database integration

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Pydantic
- Uvicorn
- Python-dotenv

## Project Structure

```text
task-management-api/
├── app/
│   ├── database/
│   │   └── connection.py
│   ├── models/
│   │   └── task.py
│   ├── schemas/
│   │   └── task.py
│   ├── routers/
│   │   └── task.py
│   └── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/UtkarshSahu9906/task-management-api.git
cd task-management-api
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create a MySQL database:

```sql
CREATE DATABASE task_management;
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_NAME=task_management
```

Use your own local MySQL credentials. Never upload your `.env` file to GitHub.

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Example Request

Create a task:

```json
{
  "title": "Learn FastAPI",
  "description": "Build a Task Management API"
}
```

## Author

Utkarsh Sahu

GitHub: https://github.com/UtkarshSahu9906
```