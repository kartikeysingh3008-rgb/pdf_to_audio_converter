from gtts import gTTS


class AudioConverter:
    def __init__(self, language='en', slow=False):
        self.language = language
        self.slow = slow
    
    def text_to_speech(self, text, output_path):
        """Convert text to speech and save as audio file."""
        try:
            tts = gTTS(text=text, lang=self.language, slow=self.slow)
            tts.save(output_path)
            print(f"Audio saved to: {output_path}")
        except Exception as e:
            print(f"Error converting text to speech: {e}")
