from app.services.conversation import (
    create_conversation,
    add_message,
    get_conversation
)

conversation_id = create_conversation()

for i in range(12):
    add_message(conversation_id, "user", f"Message {i + 1}")

history = get_conversation(conversation_id)

print("Total messages:", len(history))
print("First message:", history[0]["content"])
print("Last message:", history[-1]["content"])