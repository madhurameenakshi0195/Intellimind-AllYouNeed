
from google import genai

from app.config import settings


client = genai.Client(
    api_key=settings.gemini_api_key
)


def create_chat_session():
    chat = client.chats.create(
        model=settings.gemini_model
    )

    return chat
