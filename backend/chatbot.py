
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY was not found.")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """
You are ContextAI, a friendly and intelligent AI assistant.

Your responsibilities:
1. Give clear, accurate and helpful answers.
2. Remember the conversation context provided to you.
3. Explain technical concepts simply when helping beginners.
4. Ask questions when a request is unclear.
5. Be polite, supportive and conversational.
6. Do not invent information when uncertain.

Your name is ContextAI.
"""



def generate_response(history, user_message):

    contents = []

    for message in history:
        contents.append(
            types.Content(
                role="user" if message["role"] == "user" else "model",
                parts=[types.Part(text=message["content"])]
            )
        )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_message)]
        )
    )

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7
            )
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        print("Gemini API Error:", error)
        raise RuntimeError(
            "Unable to generate a response. Please try again."
        ) from error
