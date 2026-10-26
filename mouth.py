import requests

VOICE_URL = "http://127.0.0.1:8090/speak"

EMOJI_SOUNDS = {
    "😂": "[laugh]",
    "🤣": "[laugh]",
    "😅": "[chuckle]",
    "😭": "[sigh]",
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
    if not text.strip():
        return
    try:
        requests.post(VOICE_URL, json={"text": text}, timeout=300)
    except requests.exceptions.RequestException:
        print("   [voice server isn't running]")