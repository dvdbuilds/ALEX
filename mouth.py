import sounddevice as sd
from kokoro import KPipeline

VOICE = "bm_daniel"
SAMPLE_RATE = 24000   # Kokoro makes 24,000 sound measurements per second

pipeline = KPipeline(lang_code=VOICE[0])

EMOJI_SOUNDS = {
    "😂": "haha",
    "🤣": "hahaha",
    "😅": "heh",
    "😭": "nah",
}


def for_speech(text):
    text = text.replace("*", "").replace("#", "")

    for emoji, sound in EMOJI_SOUNDS.items():
        text = text.replace(emoji, sound)

    clean = ""
    for character in text:
        if ord(character) < 9000:
            clean = clean + character
    return clean


def speak(text):
    text = for_speech(text)
    for graphemes, phonemes, audio in pipeline(text, voice=VOICE, speed=1.1):
        sd.play(audio, SAMPLE_RATE)
        sd.wait()