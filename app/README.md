# Lightweight Analytics REST Service

A FastAPI-based analytics microservice for ingesting and analyzing user events.

## Features
- Event ingestion API
- Event count analytics
- SQLite database
- Auto-generated Swagger docs

## Tech Stack
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
