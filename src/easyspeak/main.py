from pathlib import Path

import questionary

from easyspeak.tts import text_to_mp3

VOICES = ["af_heart", "af_bella", "bf_emma", "bm_george", "bm_fable"]


def clear_screen() -> None:
    # ANSI escape: clear entire screen, move cursor to home position.
    print("\033[2J\033[H", end="", flush=True)


def main():
    while True:
        clear_screen()
        text = questionary.text("Text to speak (blank to quit):").ask()
        if not text or not text.strip():
            break

        voice = questionary.select("Voice:", choices=VOICES).ask()
        if voice is None:
            break

        filename = questionary.text("Save as:", default="speech.mp3").ask()
        if filename is None:
            break

        path = Path(filename).expanduser().with_suffix(".mp3")
        print("Generating...")
        text_to_mp3(text, path, voice=voice)
        print(f"Saved {path}")


if __name__ == "__main__":
    main()
