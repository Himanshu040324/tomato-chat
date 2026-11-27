from uuid import uuid4

MAX_MESSAGES = 10

conversations = {}


def create_conversation():
    conversation_id = str(uuid4())
    conversations[conversation_id] = []
    return conversation_id


def get_conversation(conversation_id: str):
    return conversations.get(conversation_id)


def add_message(conversation_id: str, role: str, content: str):
    if conversation_id in conversations:
        conversations[conversation_id].append({"role": role, "content": content})

        conversations[conversation_id] = conversations[conversation_id][-MAX_MESSAGES:]
