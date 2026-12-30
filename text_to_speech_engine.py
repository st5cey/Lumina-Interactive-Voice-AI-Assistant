import pyttsx3

class TTSEngine:
    def __init__(self, rate: int = 200, volume: float = 1.0, voice_index: int=1):
        """
        Initializes the offline Text-to-Speech engine using pyttsx3.
        :param rate: Speed of speaking (words per minute). Set at 200.
        :param volume: Volume level from 0.0 to 1.0.
        :param voice_index: Index of the voice to use (0 for Male, 1 for Female). Default is 1 (Female).
        """
        self.rate = rate
        self.volume = volume
        self.voice_index = voice_index
    def speak(self, text: str) -> None:
        """
        Converts input text into spoken audio on every call by initializing a fresh TTS event loop instance.
        """
        if not text:
            return

        print(f"[TTS] Speaking: {text}")
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', self.rate)
            engine.setProperty('volume', self.volume)

            #set voice
            voices = engine.getProperty('voices')
            if self.voice_index < len(voices):
                engine.setProperty('voice', voices[self.voice_index].id)
        
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print(f"[TTS] Error during speech synthesis: {e}")

    def set_voice(self, voice_index: int) -> None:
        """
        Updates the target voice index i.e. 0=Male, 1=Female
        """
        self.voice_index = voice_index

# Quick standalone test block
if __name__ == "__main__":
    tts = TTSEngine()
    tts.speak("First test statement.")
    tts.speak("Second test statement to verify continuous speech output.")