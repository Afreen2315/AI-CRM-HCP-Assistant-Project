# AI CRM HCP Assistant

This project is an AI-powered CRM system for healthcare representatives.  
It allows users to log doctor interactions using natural language instead of manually filling forms.

## Features
- Split-screen UI (Form + AI Chat)
- AI extracts structured data from conversation
- Automatic database logging
- Interaction history retrieval
- Edit interaction support

## Tech Stack
- React (Frontend UI)
- FastAPI (Backend APIs)
- SQLite + SQLAlchemy (Database)
- LangChain + Groq LLM (AI Extraction)

## How it works
1. User types doctor visit details in chat.
2. AI extracts:
   - Doctor name
   - Date
   - Product discussed
   - Sentiment
   - Materials shared
   - Follow-up date
   - Summary
3. Backend stores data.
4. Form auto-fills.

## Run Backend
cd backend
python -m uvicorn main:app --reload

## Run Frontend
cd frontend
npm start