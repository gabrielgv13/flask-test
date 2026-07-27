# Flask Test

This project is a small Flask learning app focused on building a simple user flow with routes, HTML templates, and a database-backed backend.

## What this project demonstrates
- Flask route handling for pages such as home, login, signup, and dashboard
- Integration between Python code and HTML templates
- Basic API-style request handling through Flask forms and redirects
- SQLAlchemy ORM with SQLite for persistent user storage
- A practical introduction to web app structure using Flask

## Implementation approach
The app uses Flask to manage routes and render templates, while SQLAlchemy handles database models and queries against a local SQLite database. The project is intentionally simple so it can be used as a learning reference for:
- routing and view functions
- form handling and sessions
- template rendering with dynamic values
- ORM basics with SQLite

## Project structure
- main.py: application entry point
- routes.py: Flask routes and views
- sqlite_db.py: SQLAlchemy models and database helpers
- templates/: HTML files for the UI

## Run locally
### Using a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
python main.py
```

### Using the `uv` Python manager
```bash
uv install
uv run python main.py
```

## Notes
- This repository is intended as a beginner-friendly Flask and SQLAlchemy practice project.
- The HTML Templates were vibecoded to feel more enterprise-ish.
