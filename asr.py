import tempfile
import os
import threading
import numpy as np
import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel
from config import WHISPER_MODEL, WHISPER_DEVICE, SAMPLE_RATE

model = WhisperModel(WHISPER_MODEL, device=WHISPER_DEVICE, compute_type="int8")

def record_audio() -> np.ndarray:
    """
    Enter → начать запись
    Enter → остановить запись
    """
    chunks = []
    stop_event = threading.Event()

    def callback(indata, frames, time, status):
        if not stop_event.is_set():
            chunks.append(indata.copy())

    print("\n🎤 [Enter] → начать запись")
    input()

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1,
                        dtype="float32", callback=callback):
        print("⏺  Запись... [Enter] → остановить")
        input()
        stop_event.set()

    print("✅ Запись завершена")

    if not chunks:
        return np.array([], dtype="float32")
    return np.concatenate(chunks).flatten()

def transcribe(audio_array: np.ndarray) -> str:
    if len(audio_array) == 0:
        return ""

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        sf.write(f.name, audio_array, SAMPLE_RATE)
        tmp_path = f.name

    segments, _ = model.transcribe(tmp_path, language="ru")
    text = " ".join(s.text for s in segments).strip()
    os.unlink(tmp_path)
    return text