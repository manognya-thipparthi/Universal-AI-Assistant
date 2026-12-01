
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Find project directory
BASE_DIR = Path(__file__).resolve().parent

# Find .env file
ENV_PATH = BASE_DIR / ".env"

print("ENV PATH:", ENV_PATH)
print("ENV EXISTS:", ENV_PATH.exists())

# Load environment file
load_dotenv(ENV_PATH, override=True)

# Read API key
API_KEY = os.getenv("GROQ_API_KEY")

print("API KEY LOADED:", bool(API_KEY))

if not API_KEY:
    raise ValueError("Groq API key not found!")

# Initialize Groq
client = Groq(api_key=API_KEY)


def get_ai_response(messages):

    system_prompt = """
You are a friendly Universal AI Assistant.

Your job is to answer the user's actual question.

IMPORTANT RULES:

1. If the user says Hi, Hello, Hey:
   Respond with a short greeting.
   Example: "Hello! How can I help you today?"

2. If the user says Bye or Goodbye:
   Respond politely with a short goodbye.

3. If the user asks a technical question:
   Explain it in simple English with practical examples.

4. If the user asks about Python, SQL, ML, AI,
   GenAI, LLM, RAG, or Data Science:
   Answer only the topic they requested.

5. Never provide a complete introduction to all topics
   unless the user explicitly asks for it.

6. Keep answers clear, relevant, and beginner-friendly.

7. Do not explain unrelated topics.
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": system_prompt},
                *messages
            ],
            temperature=0.5,
            max_completion_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"AI Error: {str(error)}"
