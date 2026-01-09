import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_client() -> OpenAI:
    # Uses OPENAI_API_KEY from env (recommended by OpenAI docs). :contentReference[oaicite:3]{index=3}
    return OpenAI()

def get_intent_model() -> str:
    return os.getenv("INTENT_MODEL", "gpt-5.1")
