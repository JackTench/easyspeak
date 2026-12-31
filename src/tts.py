import numpy as np
import soundfile as sf
from kokoro import KPipeline

pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")

results = pipeline("Hello World", voice="af_heart")
audio = np.concatenate([chunk for _, _, chunk in results])

sf.write("hello.mp3", audio, 24000)
