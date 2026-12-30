import os
from datetime import datetime

class ConversationManager:
    def __init__(self, filename: str = "conversation_history.txt"):
        self.filename = filename
        self.history = []
        self.exit_keywords = ["exit", "quit", "goodbye", "bye", "stop"]
        
        # Ensure file header exists
        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                f.write("=== CONVERSATION HISTORY LOG ===\n\n")

    def add_entry(self, user_text: str, assistant_text: str) -> None:
        """
        Stores an interaction in memory and appends it to conversation_history.txt.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = {
            "timestamp": timestamp,
            "user": user_text,
            "assistant": assistant_text
        }
        self.history.append(entry)

        # Write to file directly 
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}]\n")
            f.write(f"User: {user_text}\n")
            f.write(f"Assistant: {assistant_text}\n")
            f.write("-" * 40 + "\n")

    def is_exit_command(self, text: str) -> bool:
        """
        Checks if the recognized text contains exact exit triggers.
        """
        clean_text = text.lower().strip().replace("!", "").replace(".", "").replace("?", "")
        words = clean_text.split()

        #check if any of the exact words match exit keywords
        return any(keyword in words for keyword in self.exit_keywords)