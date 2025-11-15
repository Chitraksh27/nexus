# 🧠 Nexus - AI Chatbot

***Django REST + React + LangChain + Google Gemini***

Nexus is a full-stack conversational AI system with authentication, persistent sessions, chat history, and a polished UI.

It's designed to eventually support **RAG**, **Google OAuth**, **auto-naming sessions** and more.

---

## 🚀 Features

### Backend (Django + LangChain)
- 🔐 Token-based authentication
- 💭 Multi-turn AI conversations (Gemini 2.5 Flash)
- 🧠 Persistent chat history stored in Django models
- 📂 Multiple chat sessions per user
- ➕ Create, load, and delete chat sessions
- 🧱 Clean API endpoints with DRF
- ⚡ LangChain memory integrated with DB

### Frontend (React)
- ✨ Modern chat interface
- 🌗 Light/dark theme
- 📜 Markdown message rendering
- 📁 Sidebar listing all sessions
- 🗑️ Delete chat sessions
- 🔁 Smooth Session Switching
- 🔐 Token-based login system

---

## 🏗 Architecture
```
Frontend (React)
│
├── Login → /api-token-auth/
├── Fetch sessions → /api/sessions/
├── Load session → /api/history/<session_id>/
├── Delete session → /api/session/<session_id>/delete/
└── Send message → /api/chat/
│
Backend (Django + DRF)
│
├── ChatAPIView
├── SessionListAPIView
├── SessionHistoryAPIView
└── DeleteSessionAPIView
│
LangChain → Google Gemini
```

---

## 📌 Backend Components

### Chat Sessions & Messages
Two simple models:

```vbnet
ChatSession:
    user -> user
    id -> UUID
    created_at

Message:
    session -> ChatSession
    sender -> "human" | "ai"
    context -> text
    created_at
```
### LangChain Pipeline
A prompt template -> Gemini model -> memory wrapper:

```pqsql
System prompt
+ Chat history
+ User input
-> Gemini model
```

### Persistent Memory
LangChain's `RunnableWithMessageHistory` calls a custom class that loads/saved messages to the DB.

---

## 📌 Important API Endpoints

|  **Endpoint** | **Method** | **Purpose** |
| ------------- | ---------- | ----------- |
| `/api-token-auth/` | POST | Get login token |
| `/api/chat/` | POST | Chat with AI |
| `/api/sessions/` | GET | List all chat sessions | 
| `/api/history/<id>/` | GET | Load a session's message history |
| `/api/session/<id>/delete/` | DELETE | Delete a session | 

---

## 💬 Frontend Flow

### Login

- User logs in
- Token stored in `localStorage`
- All requests include:
```makefile
Authorization: Token <token>
```

### Chat Interface

- Loads user's session list on page load
- Clicking a session loads its history
- Sending a message continues the same session
- Deleting a session updates sidebar + clears chat UI

---

## 🧠 Coming Soon

### RAG-Powered Study Assistant

Nexus will be trained on all my college notes (1st-4th year)  
-> Summaries, explanations, exam prep, custom questions, concept revisions.

### Advanced Features
- 🆕 New Chat button (User voluntarily creates new sessions)
- 🔐 Google OAuth
- 🧠 Auto-renaming chats by context (GPT-style)
- 🩷 Pinned/favorite sessions
- 📄 Export chat to PDF/Markdown

---

## 🛠️ Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Add `.env`:
```ini
GEMINI_API_KEY=your_key
```

### Frontend
```powershell
cd frontend
npm install
npm run dev
```

---

## 📚 Tech Stack

- **Backend**: Django, DRF, LangChain, Gemini
- **Frontend**: React, React Router, Markdown
- **Database**: SQLite (dev)
- **Auth**: TokenAuth (Google OAuth planned)

---

## 👨‍💻 Author

**Chitraksh Sharma** - AI/ML & Full-Stack Developer

**LinkedIn**: [LinkedIn](https://linkedin.com/in/chitraksh-sharma)
