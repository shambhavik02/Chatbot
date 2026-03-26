# Django Chatbot Web Application

A full-stack chatbot web application built with Django, Django REST Framework, and Tailwind CSS. The chatbot uses a simple predefined logic to respond to user messages (like basic greetings and questions) and stores the chat history using an SQLite database. The frontend is fully responsive and communicates with the backend asynchronously using the Fetch API.

## Features

- **Backend**: Django & Django REST Framework
- **Frontend**: Django Templates & Tailwind CSS
- **Database**: SQLite (built-in)
- **Real-time feel**: AJAX requests via JavaScript `fetch` means messages appear without reloading the page.
- **Modern UI**: Clean, responsive layout with Tailwind CSS. Includes message bubbles, auto-scrolling, typing indicators, and timestamps.
- **REST API**: Centralized `/api/chat/` endpoint for sending messages and retrieving chat history.

## Setup Instructions

### Prerequisites
Make sure you have Python 3.8+ installed on your system.

### 1. Create a Virtual Environment (Optional but recommended)
Open your terminal in this project directory and run:
`python -m venv venv`

Activate it:
- Windows: `venv\Scripts\activate`
- macOS/Linux: `source venv/bin/activate`

### 2. Install Dependencies
`pip install -r requirements.txt`

### 3. Apply Database Migrations
Initialize the SQLite database and create the tables for the `ChatMessage` model.
`python manage.py makemigrations chat`
`python manage.py migrate`

### 4. Run the Development Server
`python manage.py runserver`

### 5. Access the Application
Open your browser and navigate to:
[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## API Endpoints

### `GET /api/chat/`
Retrieves all previously saved chat messages.

**Sample Response:**
```json
[
  {
    "id": 1,
    "user_message": "Hello",
    "bot_response": "Hello! How can I help you today?",
    "timestamp": "2026-03-21T17:34:00Z"
  }
]
```

### `POST /api/chat/`
Sends a new message to the bot and receives a response.

**Sample Request:**
```json
{
  "user_message": "how are you?"
}
```

**Sample Response:**
```json
{
  "id": 2,
  "user_message": "how are you?",
  "bot_response": "I'm just a simple bot, but I'm doing well!",
  "timestamp": "2026-03-21T17:35:00Z"
}
```

---
*Created as part of a moderate-level college project.*
