Bar Stock & Local Events Advisor

Backend-driven bar inventory and local event awareness application built with Python.
The system tracks stock across spirits, bottled beer, kegs, and soft drinks with image-led stock cards and visual level indicators, while factoring in upcoming local events and historical consumption rates to advise on stock levels and reorder needs.
Built with FastAPI, PostgreSQL, SQLAlchemy, Alembic, and a web frontend.

Project Structure
bar_stock_advisor/
│
├── backend/
│   ├── alembic/
│   │   └── versions/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── stock.py
│   │   │   │   └── events.py
│   │   │   └── dependencies.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── database.py
│   │   ├── models/
│   │   │   ├── stock_item.py
│   │   │   ├── stock_log.py
│   │   │   └── event.py
│   │   ├── schemas/
│   │   │   ├── stock.py
│   │   │   └── event.py
│   │   ├── services/
│   │   │   ├── burn_rate.py
│   │   │   └── event_impact.py
│   │   └── main.py
│   ├── tests/
│   │   ├── test_stock.py
│   │   ├── test_events.py
│   │   └── test_burn_rate.py
│   ├── alembic.ini
│   ├── Dockerfile
│   └── pyproject.toml
│
├── frontend/
│   ├── public/
│   │   └── images/
│   │       └── stock/
│   ├── src/
│   │   ├── components/
│   │   │   ├── StockCard.jsx
│   │   │   ├── LevelBar.jsx
│   │   │   └── EventList.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   └── package.json
│
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md

Application Structure
The application separates the FastAPI backend API and PostgreSQL data layer from the frontend dashboard.
Application
│
├── Backend API (FastAPI)
│   ├── Stock & Log Routes
│   ├── Events Routes
│   └── Burn-Rate & Event Services
│
├── PostgreSQL Database
│   ├── stock_items
│   ├── stock_logs
│   └── events
│
└── Frontend Dashboard
├── EventList
└── StockCard
└── LevelBar

Core Areas

Stock Management
Tracks bar inventory split across four categories:

Spirits

Bottled beer

Kegs

Soft drinks

Each stock item is rendered as a card with:

Item image above the item name

Current quantity, unit (bottles, kegs, cases, cans), and par level

Visual measure of the stock level (color-coded bar/fill indicator)

Quick update controls (+ / - and manual quantity adjustments) that log changes to stock_logs

Reorder alert icon and suggested minimum purchase order when stock is projected to run low

Local Events Calendar
Tracks upcoming local events that affect bar demand, such as:

Holidays (e.g., Christmas, public holidays)

Sports fixtures

Mass protests

Local festivals and events

Events include event date, category, expected impact level, and notes so staff can prepare ahead of busy periods.

Burn-Rate & Reorder Forecasting
Uses historical entries in stock_logs (separating consumption/shift deductions from restocks) to estimate how fast units are used over time.

Calculates daily burn rate (average units consumed per day over a rolling window)

Estimates days of stock remaining based on current quantity

Flags items with an icon when stock drops below the reorder threshold (such as 7 days of supply or a target par level)

Suggests a minimum purchase order quantity, with a fallback to manual par levels for newer items with limited log history

Database Models
The project deliberately separates current state, audit history, and calendar events.

stock_items
Contains the current inventory record for each drink or barrel.
Example:
{
"id": "uuid-or-int",
"name": "Guinness Draught Keg",
"category": "kegs",
"image_url": "/images/stock/guinness-keg.png",
"current_quantity": 6.0,
"par_level": 7.0,
"unit": "kegs",
"last_updated": "2026-12-14T17:00:00Z"
}

stock_logs
Logs every stock update so consumption velocity and audit history can be calculated accurately.
Example:
{
"id": "uuid-or-int",
"item_id": "uuid-or-int",
"quantity_delta": -1.0,
"reason": "shift_count",
"created_at": "2026-12-14T17:00:00Z"
}

events
Stores upcoming local events that may increase or shift bar demand.
Example:
{
"id": "uuid-or-int",
"title": "Local Derby Match",
"event_date": "2026-12-20",
"category": "sports",
"impact_level": "high",
"notes": "Expect heavy keg and bottled beer demand"
}

API Endpoints
FastAPI exposes REST endpoints and interactive OpenAPI docs at /docs.

GET /stock — List stock items (filterable by category) with level status and reorder advice
POST /stock — Add a new stock item
PATCH /stock/{id}/adjust — Update stock quantity and append a record to stock_logs
GET /events — List upcoming local events
POST /events — Add a local event
DELETE /events/{id} — Remove an event

Technologies
Current planned technologies:

Python

FastAPI

PostgreSQL

SQLAlchemy

Alembic

pytest

Docker

JavaScript / React (or HTMX / HTML & CSS)

Development

-----Stage 1 — Project Setup & Database Schema-----

Repository and folder structure [ X ]

Virtual environment and dependency setup [ X ]

PostgreSQL database configuration [ X ]

SQLAlchemy models (stock_items, stock_logs, events) [ X ]

Initial Alembic migration [ X ]

-----Stage 2 — Core API & Business Logic-----

Pydantic request/response schemas [ X ]

Stock CRUD and quick-adjust endpoints [ X ]

Event CRUD and upcoming window endpoints [ ]

Event-impact threshold logic [ ]

Burn-rate, days-remaining, and minimum purchase order service [ ]

-----Stage 3 — Visual Dashboard & Stock UI-----

Upcoming events view and add-event form [ ]

Category filter controls (All, Spirits, Bottled Beer, Kegs, Soft Drinks) [ ]

Stock cards with image above name, visual level bar, quick - / + updates, and reorder alert icon [ ]

Suggested minimum order display [ ]

-----Stage 4 — Testing, Automation & Deployment-----

pytest unit and endpoint tests [ ]

Optional external public holiday sync script [ ]

Dockerfile and docker-compose.yml setup [ ]

CI pipeline and deployment [ ]

Icebox / Post-Production

Automated public holiday import from an external holidays API

Burn-rate charts and historical usage trends per item

User roles or shift sign-in for bar staff