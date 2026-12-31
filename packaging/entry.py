"""Entry point of the frozen executable.

Run with --self-test to synthesise a short clip without any prompts, which
checks that everything the app needs at runtime was bundled.
"""

import multiprocessing
import sys
import tempfile
import traceback
from pathlib import Path


def self_test() -> None:
    import soundfile as sf
    from loguru import logger

    from easyspeak.main import VOICES
    from easyspeak.tts import get_pipeline, text_to_mp3

    # Kokoro mutes its own warnings, which say why espeak-ng didn't load.
    logger.enable("kokoro")

    # One voice per language code. The made-up word is missing from the
    # dictionary, so it exercises the bundled espeak-ng fallback too.
    voices = {voice[0]: voice for voice in VOICES}
    with tempfile.TemporaryDirectory() as tmp:
        for voice in voices.values():
            path = Path(tmp) / f"{voice}.mp3"
            text_to_mp3("Hello from easyspeak, said the blorptangle.", path, voice=voice)
            # Kokoro carries on without espeak-ng if it fails to load.
            if get_pipeline(voice[0]).g2p.fallback is None:
                raise RuntimeError(f"{voice}: espeak-ng is not available")
            duration = sf.info(path).duration
            if duration < 1:
                raise RuntimeError(f"{voice}: only {duration:.2f}s of audio")
            print(f"{voice}: OK, {duration:.2f}s of audio")


def run() -> int:
    if "--self-test" in sys.argv[1:]:
        self_test()
        return 0

    try:
        print("Loading, this can take a moment...", flush=True)
        from easyspeak.main import main

        main()
    except Exception:
        # A double-clicked exe closes its console on exit, hiding the error.
        traceback.print_exc()
        input("Something went wrong. Press Enter to close.")
        return 1
    return 0


if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(run())
