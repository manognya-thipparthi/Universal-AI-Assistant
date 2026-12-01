
import os
from pathlib import Path
from dotenv import load_dotenv

folder = Path(__file__).resolve().parent
env_file = folder / ".env"

print("Project folder:", folder)
print(".env exists:", env_file.exists())
print(".env file name:", env_file.name)

if env_file.exists():
    print("File size:", env_file.stat().st_size)

    load_dotenv(env_file, override=True)

    key = os.getenv("GROQ_API_KEY")

    print("GROQ_API_KEY found:", key is not None)
    print("API key is not empty:", bool(key and key.strip()))
else:
    print("ERROR: Cannot find .env file!")
