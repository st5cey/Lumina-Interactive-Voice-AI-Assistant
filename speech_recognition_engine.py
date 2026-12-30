import speech_recognition as sr

class SpeechEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        
        # Audio energy & pause sensitivity
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 1.5       # Wait 1.5 seconds of silence before finishing phrase
        self.recognizer.non_speaking_duration = 0.8  # Retain buffer around spoken phrases
        
        # Calibrate background noise once during initial load
        self.is_calibrated = False

    def calibrate_noise(self):
        """Calibrates microphone for ambient background noise once."""
        try:
            with sr.Microphone() as source:
                print("[STT] Calibrating background noise once...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
                self.is_calibrated = True
        except Exception as e:
            print(f"[STT] Calibration warning: {e}")

    def listen_and_transcribe(self) -> str:
        # Perform initial noise calibration on first capture only
        if not self.is_calibrated:
            self.calibrate_noise()

        with sr.Microphone() as source:
            print("[STT] Listening... Speak into your microphone!")
            try:
                # 8s wait to start speaking, 25s maximum length for full questions
                audio = self.recognizer.listen(source, timeout=8, phrase_time_limit=25)
                print("[STT] Processing speech...")
                
                text = self.recognizer.recognize_google(audio)
                print(f"[STT] You said: '{text}'")
                return text

            except sr.WaitTimeoutError:
                print("[STT] Error: No speech detected within time limit.")
                return ""
            except sr.UnknownValueError:
                print("[STT] Error: Could not understand audio clearly.")
                return ""
            except sr.RequestError as e:
                print(f"[STT] Error: Speech recognition service unavailable ({e})")
                return ""

if __name__ == "__main__":
    stt = SpeechEngine()
    result = stt.listen_and_transcribe()
    print(f"\nFinal Transcription Result: {result}")