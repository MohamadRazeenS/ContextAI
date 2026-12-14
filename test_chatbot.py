
from backend.chatbot import create_chat, send_message

chat = create_chat()

print("ContextAI is ready!")
print("Type 'exit' to stop.\n")

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("ContextAI: Goodbye!")
        break

    try:
        reply = send_message(chat, user_message)
        print("ContextAI:", reply, "\n")

    except Exception as error:
        print("An error occurred:", error)
