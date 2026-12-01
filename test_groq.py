
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

try:
    print("Connecting to Groq API...")

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": "Hello! Reply with: Groq API is working successfully."
            }
        ],
        max_completion_tokens=100
    )

    print("\nSUCCESS!")
    print(response.choices[0].message.content)

except Exception as error:
    print("\nAPI CONNECTION FAILED!")
    print("Error:", error)
