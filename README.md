# Unit Testing

A small FastAPI project for practicing unit and API testing. It includes basic user endpoints, PostgreSQL persistence, and pytest tests.

## Run locally

Replace the `YOUR_USERNAME` and `YOUR_PASSWORD` placeholders in `app/database.py` and `app/tests/test_database.py` with your local PostgreSQL credentials.

```bash
uv run uvicorn app.main:app --reload
```

Run the tests with:

```bash
uv run pytest
```

The tests use the separate `test_user_db` database.
