import sounddevice as sd
from flask import Flask, request
from chatterbox.tts_turbo import ChatterboxTurboTTS

VOICE_SAMPLE = "voice/daniel_ref.wav"

model = ChatterboxTurboTTS.from_pretrained(device="cuda")
app = Flask(__name__)


@app.route("/speak", methods=["POST"])
def speak():
    text = request.json["text"]
    wav = model.generate(text, audio_prompt_path=VOICE_SAMPLE)
    sd.play(wav.squeeze().cpu().numpy(), model.sr)
    sd.wait()
    return {"status": "done"}


print("Voice server ready.")
app.run(host="127.0.0.1", port=8090)