# AI Healthcare CRM

An AI-powered Healthcare CRM built with FastAPI, PostgreSQL, LangGraph, and Groq LLM.

## Features

- CRUD API for HCP interactions
- PostgreSQL database
- SQLAlchemy ORM
- AI-powered doctor interaction summaries
- Follow-up recommendations using Groq AI
- Swagger UI
- Postman tested

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- LangGraph
- LangChain
- Groq API
- Uvicorn

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/hcp-crm-assignment.git
```

Go to the project

```bash
cd hcp-crm-assignment/backend
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_api_key
```

Run the server

```bash
uvicorn main:app --reload
```

Open Swagger

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Home

```
GET /
```

### Create Interaction

```
POST /interactions
```

### AI Chat

```
POST /ai/chat
```

## Project Structure

```
backend/
│── agent/
│── main.py
│── database.py
│── models.py
│── schemas.py
│── .env
```

## Author

Deepak Tomar