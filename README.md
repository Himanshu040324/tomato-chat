# Tomato AI – Customer Support Chatbot

Tomato AI is an AI-powered customer support chatbot built for a food-ordering application. It helps customers with queries related to food orders, refunds, delivery issues, and food quality.

The application uses a FastAPI backend integrated with the Groq API for AI-powered responses and a Next.js frontend for an interactive chat experience.

## Project Preview

![Tomato AI Chatbot Interface](./assets/tomato-chat-preview.png.png)

## Features

- **AI-powered responses:** Uses Groq LLM API to generate contextual customer support responses.
- **Real-time streaming:** Displays AI responses progressively as they are generated.
- **Conversation management:** Maintains conversation history using in-memory storage.
- **Context awareness:** Uses previous messages to maintain conversation context.
- **Company policies:** Provides policy-based responses using predefined company knowledge.
- **Input validation:** Validates incoming chat requests using Pydantic.
- **New conversation:** Allows users to start a fresh conversation.
- **Message timestamps:** Displays timestamps for chat messages.
- **Response status:** Distinguishes between thinking, generating, completed, and failed responses.
- **Responsive chat interface:** Built using Next.js and Tailwind CSS.

## Tech Stack

**Frontend:** Next.js, React, TypeScript, Tailwind CSS

**Backend:** Python, FastAPI, Pydantic, Uvicorn

**AI Integration:** Groq API, OpenAI Python SDK

## Project Structure

```text
tomato-chat/
├── assets/
│   └── tomato-chat-preview.png
├── backend/
│   ├── app/
│   │   ├── knowledge/
│   │   ├── services/
│   │   ├── main.py
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── test/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   └── app/
│   ├── public/
│   └── package.json
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- A Groq API key

### Backend Setup

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside `backend`:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL=openai/gpt-oss-20b
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend: `http://localhost:3000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health endpoint |
| POST | `/chat` | Standard chat response |
| POST | `/chat/stream` | Streaming chat response |

## Conversation Management

- Each conversation receives a unique UUID.
- Previous messages are passed to the AI to maintain context.
- Only the latest 10 messages are retained per conversation.
- Starting a new conversation creates a fresh conversation ID.

**Note:** Conversations use in-memory storage and are lost when the backend restarts. This project does not use a database.

## Future Improvements

- Persistent conversation storage.
- Authentication and user-specific chat history.
- Improved error handling for interrupted streams.
- Deployment and production configuration.

## License

This project is available for educational and portfolio purposes.