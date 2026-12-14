
from backend.chatbot import generate_response
from backend.context_manager import ContextManager

memory = ContextManager(max_messages=10)

conversation_id = "test_chat"

print("ContextAI Memory Integration Test")
print("Type 'exit' to stop.\n")

while True:

    user_message = input("You: ")

    if user_message.lower() == "exit":
        break

    try:
        history = memory.get_history(conversation_id)

        reply = generate_response(history, user_message)

        print("ContextAI:", reply, "\n")

        # Save both sides of the conversation
        memory.add_message(conversation_id, "user", user_message)
        memory.add_message(conversation_id, "assistant", reply)

    except Exception as error:
        print("Error:", error)
