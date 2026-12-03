# Blog Management System

A web-based blogging platform built with **Python Flask**. It uses SQLite by default for local development and can also be configured to use MySQL.

## Features
- User registration, login, logout (hashed passwords)
- Create, read, update, delete blog articles
- Author-only access control for edit/delete
- Search the public archive by title or content, sort by newest/oldest, and page through results
- Responsive Jinja2 + Bootstrap templates

## Tech Stack
Python, Flask, SQLite/MySQL, Flask-SQLAlchemy, Flask-Login, Flask-WTF, Jinja2, Bootstrap

## Setup
```bash
# 1. Clone & enter
git clone <your-repo-url>
cd blog-management-system

# 2. Virtual environment
python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate

# 3. Install deps
pip install -r requirements.txt

# 4. Run (SQLite database and tables are created automatically)
python run.py
```

When running locally, the app is available at http://127.0.0.1:5000. This
address is only reachable from your computer. To make the app available to
others with a public URL, deploy it to Render:

1. Push this project to a GitHub repository.
2. In Render, choose **New +** > **Blueprint** and connect that repository.
3. Apply the configuration in `render.yaml`. It creates a web service and a
   PostgreSQL database; Render provides the public `onrender.com` URL when the
   deployment succeeds.

Render sets the required port and secret key automatically. The free PostgreSQL
database is intended for evaluation and may have a limited lifetime; use a
database plan with persistent storage for production data.
To use MySQL instead, set `DATABASE_URL` in `.env` to your MySQL SQLAlchemy URL,
start MySQL, and create the database using `database/schema.sql` before running
the app.
