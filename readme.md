# FastAPI Notes API

A simple REST API built with FastAPI for managing notes.

## Features
- Create, Read, Update, Delete notes
- Built with FastAPI + Pydantic
- Auto-generated Swagger docs at `/docs`

## Run Locally
pip install fastapi uvicorn
uvicorn notes_api:app --reload