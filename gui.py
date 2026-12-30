import threading
import customtkinter as ctk

from speech_recognition_engine import SpeechEngine
from llm_engine import LLMEngine
from text_to_speech_engine import TTSEngine
from conversation import ConversationManager

# Lumina Theme Configuration

ctk.set_appearance_mode("Dark")

PALETTE = {
    "bg_dark": "#1A1723",        # Deep velvet night background
    "card_bg": "#252033",        # Soft plum card containers
    "accent_pink": "#FF80BF",     # Pastel blossom pink
    "accent_purple": "#B388FF",   # Soft lavender accent
    "status_blue": "#80D8FF",     # Soft sky blue for listening
    "status_yellow": "#FFE082",   # Warm pastel yellow for thinking
    "status_green": "#A5D6A7",    # Pastel mint for speaking
    "status_coral": "#FFAB91",    # Soft coral for warnings/exit
    "text_main": "#F3E5F5",       # Soft white with a tiny hint of lavender
    "text_muted": "#B39DDB"       # Soft violet subtitle text
}

class LuminaGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("✨ Lumina — Your Conversational AI Companion")
        self.geometry("640x580")
        self.configure(fg_color=PALETTE["bg_dark"])
        self.resizable(True, True)

        # Core Backend Modules
        self.stt = SpeechEngine()
        self.llm = LLMEngine()
        self.tts = TTSEngine()
        self.manager = ConversationManager()
        
        # Default voice setup (1 = Female, 0 = Male)
        self.tts.set_voice(1)
        self.awaiting_exit_confirmation = False
        self.is_running = False

        self._build_ui()

    def _build_ui(self):
        # Header Container
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(12, 2))

        self.avatar_label = ctk.CTkLabel(
            self.header_frame, 
            text="🌸✨", 
            font=ctk.CTkFont(size=26)
        )
        self.avatar_label.pack()

        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text="Lumina", 
            font=ctk.CTkFont(family="Comfortaa", size=22, weight="bold"),
            text_color=PALETTE["accent_pink"]
        )
        self.title_label.pack(pady=(1, 0))

        self.subtitle_label = ctk.CTkLabel(
            self.header_frame, 
            text="Your cozy voice companion • Ready to chat!", 
            font=ctk.CTkFont(size=11), 
            text_color=PALETTE["text_muted"]
        )
        self.subtitle_label.pack()

        # Status Pill / Badge
        self.status_card = ctk.CTkFrame(
            self, 
            fg_color=PALETTE["card_bg"], 
            corner_radius=16, 
            height=36
        )
        self.status_card.pack(pady=8, padx=25, fill="x")

        self.status_label = ctk.CTkLabel(
            self.status_card, 
            text="✨ Status: Resting quietly...", 
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=PALETTE["text_muted"]
        )
        self.status_label.pack(pady=6)

        # Scrollable Chat Container
        self.chat_container = ctk.CTkFrame(
            self, 
            fg_color=PALETTE["card_bg"], 
            corner_radius=14
        )
        self.chat_container.pack(pady=5, padx=25, fill="both", expand=True)

        self.chat_history = ctk.CTkTextbox(
            self.chat_container, 
            fg_color="transparent",
            text_color=PALETTE["text_main"],
            font=ctk.CTkFont(size=12), 
            wrap="word"
        )
        self.chat_history.pack(pady=10, padx=10, fill="both", expand=True)
        self.chat_history.configure(state="disabled")

        # Action Button
        self.action_button = ctk.CTkButton(
            self, 
            text="✨ Wake Up Lumina", 
            command=self.toggle_session,
            height=42, 
            width=220,
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=21,
            fg_color=PALETTE["accent_pink"],
            hover_color="#FF4081",
            text_color="#1A1723"
        )
        self.action_button.pack(pady=12)

        self.append_chat("Lumina 🌸", "Hi there! Click 'Wake Up Lumina' and speak to me anytime!")

    def update_status(self, emoji: str, text: str, color: str):
        self.status_label.configure(text=f"{emoji} Status: {text}", text_color=color)

    def append_chat(self, sender: str, message: str):
        self.chat_history.configure(state="normal")
        self.chat_history.insert("end", f"{sender}\n{message}\n\n")
        self.chat_history.see("end")
        self.chat_history.configure(state="disabled")

    def is_affirmative(self, text: str) -> bool:
        clean = text.lower().strip()
        yes_words = ["yes", "yeah", "yep", "sure", "correct", "affirmative", "please do", "ok", "okay"]
        return any(word in clean for word in yes_words)

    def toggle_session(self):
        if not self.is_running:
            self.is_running = True
            self.action_button.configure(
                text="🎀 Sleep For Now", 
                fg_color="#E91E63", 
                hover_color="#C2185B",
                text_color="#FFFFFF"
            )
            threading.Thread(target=self.run_voice_loop, daemon=True).start()
        else:
            self.is_running = False
            self.update_status("💤", "Resting quietly...", PALETTE["text_muted"])
            self.action_button.configure(
                text="✨ Wake Up Lumina", 
                fg_color=PALETTE["accent_pink"], 
                hover_color="#FF4081",
                text_color="#1A1723"
            )

    def run_voice_loop(self):
        """Background continuous thread handling voice loop."""
        # Calibrate background noise ONCE when waking up
        self.update_status("🎧", "Calibrating mic...", PALETTE["status_yellow"])
        self.stt.calibrate_noise()

        welcome_msg = "Hello! I'm listening. What's on your mind today?"
        self.update_status("💖", "Speaking to you...", PALETTE["status_green"])
        self.append_chat("Lumina 🌸", welcome_msg)
        self.tts.speak(welcome_msg)

        while self.is_running:
            self.update_status("🎧", "Listening closely...", PALETTE["status_blue"])
            user_input = self.stt.listen_and_transcribe()

            if not user_input or not self.is_running:
                continue

            self.append_chat("You 💬", user_input)

            # Exit confirmation handling
            if self.awaiting_exit_confirmation:
                if self.is_affirmative(user_input):
                    farewell = "Goodbye! Have a sweet and wonderful day!"
                    self.update_status("👋", "Saying goodbye...", PALETTE["status_coral"])
                    self.append_chat("Lumina 🌸", farewell)
                    self.tts.speak(farewell)
                    self.manager.add_entry(user_input, farewell)
                    self.is_running = False
                    self.after(0, self.reset_ui_after_exit)
                    break
                else:
                    resume_msg = "Yay! I'm glad you're staying. What should we talk about next?"
                    self.update_status("💖", "Speaking to you...", PALETTE["status_green"])
                    self.append_chat("Lumina 🌸", resume_msg)
                    self.tts.speak(resume_msg)
                    self.manager.add_entry(user_input, resume_msg)
                    self.awaiting_exit_confirmation = False
                    continue

            # LLM response generation
            self.update_status("🤔", "Thinking of a response...", PALETTE["status_yellow"])
            response_text, is_exit = self.llm.generate_response(user_input)

            if is_exit:
                confirm_prompt = "I heard you say goodbye. Are you sure you want us to stop chatting?"
                self.update_status("❓", "Waiting for exit confirmation...", PALETTE["status_coral"])
                self.append_chat("Lumina 🌸", confirm_prompt)
                self.tts.speak(confirm_prompt)
                self.manager.add_entry(user_input, confirm_prompt)
                self.awaiting_exit_confirmation = True
            else:
                self.update_status("💖", "Speaking to you...", PALETTE["status_green"])
                self.append_chat("Lumina 🌸", response_text)
                self.tts.speak(response_text)
                self.manager.add_entry(user_input, response_text)

        self.update_status("💤", "Resting quietly...", PALETTE["text_muted"])

    def reset_ui_after_exit(self):
        self.action_button.configure(
            text="✨ Wake Up Lumina", 
            fg_color=PALETTE["accent_pink"], 
            hover_color="#FF4081",
            text_color="#1A1723"
        )

if __name__ == "__main__":
    app = LuminaGUI()
    app.mainloop()