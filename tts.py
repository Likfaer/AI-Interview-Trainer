import torch
import sounddevice as sd

# === settings ===
SPEAKER = "kseniya"
SAMPLE_RATE_TTS = 48000
DEVICE = torch.device("cpu")
# === ====

class SileroTTS:
    def __init__(self):
        print("🔊 Загрузка Silero TTS...")
        result = torch.hub.load(
            repo_or_dir="snakers4/silero-models",
            model="silero_tts",
            language="ru",
            speaker="v4_ru",
            trust_repo=True
        )
        self.model = result[0]
        self.model.to(torch.device("cpu"))
        print(f"✅ Silero загружен, спикеры: {self.model.speakers}")

    def speak(self, text: str):
        if not text.strip():
            return
        try:
            audio = self.model.apply_tts(
                text=text,
                speaker=SPEAKER,
                sample_rate=SAMPLE_RATE_TTS,
                put_accent=True,
                put_yo=True
            )
            sd.play(audio.numpy(), samplerate=SAMPLE_RATE_TTS)
            sd.wait()
        except Exception as e:
            import traceback
            print(f"[TTS error] {e}")
            traceback.print_exc()

# Единственный экземпляр — создаётся при импорте
tts = SileroTTS()

def speak(text: str):
    tts.speak(text)

