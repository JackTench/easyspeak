from pathlib import Path

import questionary

from easyspeak.tts import text_to_mp3


def main():
    text = questionary.text("Text:").ask()
    text_to_mp3(text, Path("speech.mp3"), voice="bf_emma")
    print("Saved speech.mp3")


if __name__ == "__main__":
    main()
