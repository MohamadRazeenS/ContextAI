
from backend.context_manager import ContextManager

memory = ContextManager(max_messages=4)

memory.add_message("chat1", "user", "My name is Razeen.")
memory.add_message("chat1", "assistant", "Nice to meet you!")
memory.add_message("chat1", "user", "I study Information Technology.")
memory.add_message("chat1", "assistant", "That's great!")

print("Conversation history:")
print(memory.get_history("chat1"))

print("\nAdding another message...")

memory.add_message("chat1", "user", "I am building ContextAI.")

print("\nUpdated history:")
print(memory.get_history("chat1"))
