# Lumina: Interactive Voice AI Assistant
**DSA 3201: Deep Learning (Assignment 3)**

Lumina is a real-time, multi-turn conversational voice assistant built with Python. It integrates Automatic Speech Recognition (ASR), Google's Gemini Large Language Model API with structured output schema validation, and an offline Text-to-Speech (TTS) engine, all wrapped in a dark-mode graphical user interface.

---

## Features

* **Real-Time Speech-to-Text (STT):** Captures microphone audio using PyAudio and transcribes speech via the Google Speech ASR engine with dynamic ambient noise adjustment.
* **Intelligent Conversational LLM:** Powered by `gemini-3.5-flash-lite` for low-latency responses, context retention, and intent extraction.
* **Offline Text-to-Speech (TTS):** Uses `pyttsx3` with female (`Microsoft Zira`) and male (`Microsoft David`) voice selection options.
* **Smart Exit Confirmation:** Evaluates user intent using Pydantic structured output (`AssistantResponse`) and requests explicit confirmation before ending a session.
* **Persistent History Logging:** Saves every turn with timestamps directly to `conversation_history.txt`.
* **Cozy CustomTkinter GUI:** Non-blocking multi-threaded GUI with live status badges (`Listening...`, `Thinking...`, `Speaking...`).

---

## Project Structure

```text
SpeechAssistant/
│
├── assets/                       # Application visual assets & screenshots
├── main.py                       # CLI execution entry point
├── gui.py                        # CustomTkinter GUI application
├── speech_recognition_engine.py  # Speech-to-Text (STT) module
├── llm_engine.py                 # Gemini LLM integration & memory
├── text_to_speech_engine.py      # Text-to-Speech (TTS) module
├── conversation.py               # History logging & intent evaluation
├── utils.py                      # Auxiliary helper functions
├── Speech assistant report.docx  # Project report
├── requirements.txt              # Project dependency list
├── README.md                     # Project setup & user guide
└── .gitignore                    # Excludes local secrets and environment files

```

Create a local `.env` file containing `GEMINI_API_KEY=<your-api-key>` before running the assistant. The `.env` file is intentionally excluded from Git; `conversation_history.txt` is generated as the assistant runs.
