# Task Management App

A FastAPI backend for managing tasks with user authentication, JWT authorization, and Alembic database migrations.

## Features

- User registration (with background email confirmation) and login
- JWT-based authentication
- Task CRUD operations (`create`, `read`, `update`, `delete`) scoped to authenticated users
- Database schema migrations with Alembic

## Tech Stack

- **FastAPI**
- **SQLAlchemy** & **Alembic**
- **PyJWT** & **pwdlib** (Argon2)
- **Pydantic Settings**
- **FastAPI-Mail**
- **Uvicorn**

## Setup & Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd task_management_app
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Copy `.env.example` to `.env` and fill in your own values (never commit `.env`):
   ```env
   DB_CONNECTION=sqlite:///./task_app.db
   SECRET_KEY=your-secret-key
   ALGORITHM=HS256
   EXP_TIME=30

   MAIL_USERNAME=your-email@example.com
   MAIL_PASSWORD=your-app-password
   MAIL_FROM=your-email@example.com
   MAIL_PORT=587
   MAIL_SERVER=smtp.gmail.com
   MAIL_FROM_NAME=Task Management App
   MAIL_STARTTLS=True
   MAIL_SSL_TLS=False
   ```

5. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

6. **Start the server**
   ```bash
   uvicorn main:app --reload
   ```

   API docs will be available at `http://127.0.0.1:8000/docs`.

## API Endpoints

### Users (`/users`)
- `POST /users/register` — Register a new user
- `POST /users/login` — Login and get a JWT token
- `GET /users/is_auth` — Get the current authenticated user

### Tasks (`/tasks`) *(Requires `Authorization: Bearer <token>`)*
- `POST /tasks/create` — Create a task
- `GET /tasks/all_tasks` — Get all tasks for the logged-in user
- `GET /tasks/one_task/{task_id}` — Get a task by ID
- `PUT /tasks/update_task/{task_id}` — Update a task
- `DELETE /tasks/delete_task/{task_id}` — Delete a task
