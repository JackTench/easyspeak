from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline

SAMPLE_RATE = 24_000


@lru_cache
def get_pipeline(lang_code: str) -> KPipeline:
    return KPipeline(lang_code=lang_code, repo_id="hexgrad/Kokoro-82M")


def text_to_mp3(text: str, path: Path, voice: str = "af_heart", speed: float = 1.0) -> None:
    if not text.strip():
        raise ValueError("No text to speak")

    pipeline = get_pipeline(voice[0])
    results = pipeline(text, voice=voice, speed=speed)
    audio = np.concatenate([chunk for _, _, chunk in results])
    sf.write(path, audio, SAMPLE_RATE)
