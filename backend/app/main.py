
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router

app = FastAPI(
    title="Tomato Chat API",
    description="AI-powered customer support chatbot",
    version="1.0.0"
)

# Allow requests from our Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Conversation-ID"],
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Tomato Chat API",
        "status": "running"
    }
