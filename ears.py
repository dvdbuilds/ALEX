import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000   # Whisper wants 16,000 sound measurements per second

model = WhisperModel("small.en", device="cpu", compute_type="int8")


def record():
    chunks = []

    def save_chunk(indata, frames, time, status):
        chunks.append(indata.copy())

    input("   [Enter] to talk...")
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="float32", callback=save_chunk):
        input("   Listening... [Enter] when done.")

    return np.concatenate(chunks).flatten()


def listen():
    audio = record()
    segments, info = model.transcribe(audio, vad_filter=True, initial_prompt="Dave is talking to ALEX, his AI.")

    text = ""
    for segment in segments:
        text = text + segment.text
    return text.strip()