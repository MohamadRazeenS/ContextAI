
# ContextAI – AI Chatbot with Persistent Memory

ContextAI is an AI-powered conversational chatbot built using
Google Gemini, Python, FastAPI, JavaScript, HTML and CSS.

It maintains separate conversations, remembers previous messages,
and stores conversation history using SQLite.

## Features

- AI-powered responses using Google Gemini.
- Multi-turn conversational memory.
- Separate conversation histories.
- Persistent storage using SQLite.
- Conversation history sidebar.
- Create, switch and delete conversations.
- Markdown formatting for AI responses.
- Code block rendering.
- Message timestamps.
- Custom system prompt and chatbot personality.
- Context-window management.
- API error handling and request timeout.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Google Gemini API | AI response generation |
| FastAPI | Backend API |
| SQLite | Persistent conversation storage |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Git and GitHub | Version control |

## Project Structure

```text
ContextAI/
├── backend/
│   ├── main.py
│   ├── chatbot.py
│   ├── context_manager.py
│   └── database.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MohamadRazeenS/ContextAI.git
```

### 2. Open the project directory

```bash
cd ContextAI
```

### 3. Create a virtual environment

```bash
py -3.14 -m venv venv
```

### 4. Activate the environment (Windows CMD)

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a file named `.env` in the project root.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

Get an API key from:

https://aistudio.google.com/apikey

Never share your API key publicly.

### 7. Start the backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 8. Start the frontend

Open another CMD window, navigate to the project directory and run:

```bash
python -m http.server 5500 --directory frontend
```

Open:

http://127.0.0.1:5500

## How It Works

1. The user sends a message through the web interface.
2. JavaScript sends the message to the FastAPI backend.
3. The backend retrieves the conversation history from SQLite.
4. Gemini receives the recent conversation context and generates a response.
5. The backend saves both the user message and AI response.
6. The frontend displays the generated response.

## Memory Management

ContextAI uses SQLite to preserve conversations even after restarting
the backend.

The latest 10 stored messages are supplied as context to Gemini
for each response.

## Future Improvements

- Conversation summarization for longer conversations.
- User authentication.
- Cloud database integration.
- Online deployment.
- Improved conversation search.

## Author

**Mohamad Razeen S**

B.Tech Information Technology

GitHub: https://github.com/MohamadRazeenS
