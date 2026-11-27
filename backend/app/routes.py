from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.services.llm import generate_response
from app.services.conversation import create_conversation, get_conversation, add_message
from fastapi.responses import StreamingResponse
from app.services.llm import generate_response_stream

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    # Create or retrieve conversation
    if request.conversation_id is None:
        conversation_id = create_conversation()
        history = []
    else:
        conversation_id = request.conversation_id
        history = get_conversation(conversation_id)

        if history is None:
            raise HTTPException(status_code=404, detail="Conversation not found")

    # Prepare messages for the LLM
    messages = history + [{"role": "user", "content": request.message}]

    try:
        ai_response = await generate_response(messages)

        # Save both messages
        add_message(conversation_id, "user", request.message)
        add_message(conversation_id, "assistant", ai_response)

        return ChatResponse(response=ai_response, conversation_id=conversation_id)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The AI service is currently unavailable. Please try again later.",
        )


@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):

    # Create or retrieve conversation
    if request.conversation_id is None:
        conversation_id = create_conversation()
        history = []
    else:
        conversation_id = request.conversation_id
        history = get_conversation(conversation_id)

        if history is None:
            raise HTTPException(status_code=404, detail="Conversation not found")

    messages = history + [{"role": "user", "content": request.message}]

    async def generate():
        full_response = ""

        try:
            async for chunk in generate_response_stream(messages):
                full_response += chunk
                yield chunk

            # Save messages after successful generation
            add_message(conversation_id, "user", request.message)
            add_message(conversation_id, "assistant", full_response)

        except Exception:
            yield "\nSorry, something went wrong while generating the response."

    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={
            "X-Conversation-ID": conversation_id,
            "Cache-Control": "no-cache",
        },
    )
