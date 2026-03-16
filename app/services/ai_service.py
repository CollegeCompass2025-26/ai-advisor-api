import google.generativeai as genai
from app.core.config import settings
from app.models import ChatMessage
import logging

logger = logging.getLogger(__name__)

class AIService:
    def __init__(self):
        genai.configure(api_key=settings.GOOGLE_GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.AI_MODEL_NAME)

    async def get_response(self, message: str, history: list[ChatMessage], user_context: dict = None) -> str:
        try:
            # System instruction (Generic Advisor) - Porting structure from original
            system_instruction = (
                "You are a Professional Career Guidance Counselor AI. "
                "Your role is to help users understand possible career paths. "
            )
            if user_context:
                system_instruction += f"\nUSER PROFILE CONTEXT:\n{user_context}"

            # Create model with system instruction
            model = genai.GenerativeModel(
                model_name=settings.AI_MODEL_NAME,
                system_instruction=system_instruction
            )

            # Convert internal model history to Gemini format
            chat_history = [
                {
                    "role": "user",
                    "parts": [{"text": "Hello, I need some academic advice."}],
                },
                {
                    "role": "model",
                    "parts": [{"text": "Hello! I am your AI Advisor. I'm ready to help you plan your academic journey. What's on your mind today?"}],
                }
            ]
            
            for msg in history:
                chat_history.append({
                    "role": "user" if msg.role == "user" else "model",
                    "parts": [{"text": msg.content}]
                })

            # Start chat with history
            chat = model.start_chat(history=chat_history)
            
            # Send message
            response = await chat.send_message_async(message)
            return response.text
        except Exception as e:
            logger.error(f"Error getting AI response: {e}")
            raise e

ai_service = AIService()
