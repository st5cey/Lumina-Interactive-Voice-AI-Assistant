import sys
from speech_recognition_engine import SpeechEngine
from llm_engine import LLMEngine
from text_to_speech_engine import TTSEngine
from conversation import ConversationManager

def is_affirmative(text: str) -> bool:
    """Helper to check if user confirmed 'yes'."""
    clean = text.lower().strip()
    yes_words = ["yes", "yeah", "yep", "sure", "correct", "affirmative", "please do"]
    return any(word in clean for word in yes_words)

def main():
    print("=" * 50)
    print("   INTERACTIVE SPEECH RECOGNITION & CONVERSATIONAL AI")
    print("=" * 50)

    # Initialize modules
    stt = SpeechEngine()
    llm = LLMEngine()
    tts = TTSEngine()
    manager = ConversationManager()

    tts.set_voice(1)  # 1 = Female, 0 = Male

    welcome_msg = "Hello! I am your AI Assistant. How can I help you today?"
    print(f"\nAssistant: {welcome_msg}")
    tts.speak(welcome_msg)

    # Confirmation state flag
    awaiting_exit_confirmation = False

    while True:
        # 1. Listen for speech
        user_input = stt.listen_and_transcribe()

        if not user_input:
            continue

        print(f"\nYou: {user_input}")

        # -------------------------------------------------------------
        # STATE 1: If previously asked "Are you sure you want to exit?"
        # -------------------------------------------------------------
        if awaiting_exit_confirmation:
            if is_affirmative(user_input):
                # User confirmed they want to leave
                farewell = "Goodbye! Have a wonderful day."
                print(f"\nAssistant: {farewell}")
                tts.speak(farewell)
                manager.add_entry(user_input, farewell)
                break
            else:
                # User declined exit or said something else
                resume_msg = "Got it, let's keep going! What else can I help you with?"
                print(f"\nAssistant: {resume_msg}")
                tts.speak(resume_msg)
                manager.add_entry(user_input, resume_msg)
                awaiting_exit_confirmation = False
                continue

        # -------------------------------------------------------------
        # STATE 2: Normal conversation flow
        # -------------------------------------------------------------
        response_text, is_exit = llm.generate_response(user_input)

        if is_exit:
            # Trigger confirmation request instead of shutting down immediately
            confirm_prompt = "I heard you say goodbye. Are you sure you want to exit?"
            print(f"\nAssistant: {confirm_prompt}")
            tts.speak(confirm_prompt)
            manager.add_entry(user_input, confirm_prompt)
            
            # Set flag to inspect the NEXT user response
            awaiting_exit_confirmation = True
        else:
            # Normal interaction
            print(f"\nAssistant: {response_text}")
            tts.speak(response_text)
            manager.add_entry(user_input, response_text)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        sys.exit(0)