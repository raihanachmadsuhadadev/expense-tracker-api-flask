# Expense Tracker API

## Overview

An intermediate Flask mini project focused on REST API design, ORM persistence, filtering, database aggregation, validation, centralized JSON errors, and automated testing.

## Features

- Create, list, inspect, update, and delete expenses
- Category and date-range filtering
- Aggregated expense summary and grouped category totals
- Manual request validation and JSON error responses
- Automated API tests with an isolated temporary SQLite database

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- pytest

## Flask Concepts Practiced

Application Factory, Blueprint routing, Flask configuration, request JSON, query parameters, error handlers, Flask test client, and application contexts.

## Project Structure

```text
app/
├── models/       Expense model
├── routes/       Expense Blueprint
├── utils/        Validation, serialization, and filters
├── __init__.py   Application Factory
├── errors.py
└── extensions.py
tests/            Isolated API and summary tests
instance/         Development SQLite location
```

## Expense Data Model

`id`, `title`, `amount`, `category`, `expense_date`, `note`, `created_at`, and `updated_at`.

## Categories

Exact accepted values: `Food`, `Transport`, `Bills`, `Shopping`, `Health`, `Education`, `Entertainment`, and `Other`.

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/expenses` | Create an expense |
| GET | `/api/expenses` | List and filter expenses |
| GET | `/api/expenses/summary` | Aggregate expenses |
| GET | `/api/expenses/<id>` | Expense detail |
| PATCH | `/api/expenses/<id>` | Partial update |
| DELETE | `/api/expenses/<id>` | Delete an expense |

## Filtering

Use `category`, `date_from`, and `date_to`, separately or together:

```text
/api/expenses?category=Food
/api/expenses?date_from=2026-08-01&date_to=2026-08-31
```

## Expense Summary

The summary uses SQL aggregation for total amount, count, and category groups. It accepts the same filters as the expense list.

## Validation

Invalid fields return HTTP 422 with a `Validation failed.` message and field-level `details`. Invalid JSON returns HTTP 400.

## Testing

```powershell
python -m pytest
```

Tests use a temporary SQLite file and never touch the development database.

## Getting Started

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app app run --debug
```

The API runs at `http://127.0.0.1:5000`.

## Screenshots

### Create Expense

![Create Expense](./screenshots/create-expense.png)

### Expense List

![Expense List](./screenshots/expense-list.png)

### Expense Summary

![Expense Summary](./screenshots/expense-summary.png)

## Project Scope

This project intentionally excludes authentication, a frontend, budget and income tracking, charts, Docker, and advanced finance features.
