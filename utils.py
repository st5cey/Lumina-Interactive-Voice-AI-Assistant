import os
import speech_recognition as sr

def list_available_microphones() -> list:
    """
    Returns a list of connected microphone names available on the device.
    """
    try:
        return sr.Microphone.list_microphone_names()
    except Exception as e:
        print(f"[Utils] Error detecting microphones: {e}")
        return []

def export_history_to_markdown(input_file: str = "conversation_history.txt", output_file: str = "conversation_export.md") -> str:
    """
    Converts conversation_history.txt into a clean Markdown document.
    """
    if not os.path.exists(input_file):
        return "History file does not exist yet."

    try:
        with open(input_file, "r", encoding="utf-8") as infile:
            lines = infile.readlines()

        with open(output_file, "w", encoding="utf-8") as outfile:
            outfile.write("# 🌸 Lumina Session Export\n\n")
            for line in lines:
                if line.startswith("User:"):
                    outfile.write(f"**You:** {line.replace('User:', '').strip()}\n\n")
                elif line.startswith("Assistant:"):
                    outfile.write(f"**Lumina:** {line.replace('Assistant:', '').strip()}\n\n---\n\n")

        return f"Successfully exported conversation history to {output_file}."
    except Exception as e:
        return f"Failed to export history: {e}"

if __name__ == "__main__":
    print("Available Microphones:")
    for idx, name in enumerate(list_available_microphones()):
        print(f"  [{idx}] {name}")