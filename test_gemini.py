
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Retrieve the API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Send a test message
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello Gemini! I am building my first AI chatbot called ContextAI. Introduce yourself briefly."
)

# Display Gemini's response
print("\n--- ContextAI API Test ---")
print(response.text)

# Close the client
client.close()
