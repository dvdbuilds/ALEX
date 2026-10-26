import numpy as np
import soundfile as sf
from kokoro import KPipeline

pipeline = KPipeline(lang_code="b")
text = ("Evening. This is ALEX. I keep an eye on things, I tell you the truth, "
        "and I don't waste your time. Right then, what are we working on today?")

pieces = []
for graphemes, phonemes, audio in pipeline(text, voice="bm_daniel", speed=1.0):
    pieces.append(audio)

sf.write("daniel_ref.wav", np.concatenate(pieces), 24000)
print("Saved daniel_ref.wav")