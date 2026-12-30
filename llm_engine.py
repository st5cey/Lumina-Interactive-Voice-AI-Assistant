import os
from dotenv import load_dotenv
from google import genai
from google.genai import types # Imports configuration and data structures used to customize how one interacts with Gemini
from pydantic import BaseModel, Field # Pydantic is a Python library used for data validations and settings management to ensure that data the application receives matches the exact structure and data types expected 

load_dotenv()

# Define the structured output model using Pydantic
class AssistantResponse(BaseModel):
    reply: str = Field(description="The spoken answer to the user. Keep it to 1-3 sentences.")
    is_exit: bool = Field(description="True if the user expressed a desire to end, exit, quit, or leave the conversation. Otherwise False.")

class LLMEngine:
    def __init__(self, model_name: str = "gemini-3.5-flash-lite"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found! Please check your .env file.")

        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name
        
        system_instruction = (
            "You are a helpful voice assistant. Answer concisely (1 to 3 sentences max). "
            "Detect if the user wants to leave/exit the chat (e.g. 'bye', 'I'm done', 'talk later', 'stop')."
        )
        
        # Enforce structured output schema
        self.chat = self.client.chats.create(
            model=self.model_name,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
                response_mime_type="application/json",
                response_schema=AssistantResponse,
            )
        )

    def generate_response(self, user_prompt: str) -> tuple[str, bool]:
        """
        Returns a tuple: (reply_text, is_exit_flag)
        """
        if not user_prompt.strip():
            return "I didn't catch that. Could you please repeat?", False

        try:
            print("[LLM] Processing query with Gemini...")
            # Use parse to automatically map JSON response to Pydantic object
            response = self.chat.send_message(user_prompt)
            data = AssistantResponse.model_validate_json(response.text)
            return data.reply, data.is_exit
        except Exception as e:
            print(f"[LLM] Error communicating with API: {e}")
            return "I ran into a problem processing that request.", False