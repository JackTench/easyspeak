from pathlib import Path

from easyspeak.tts import text_to_mp3


def main():
    text = input("Text: ")
    text_to_mp3(text, Path("speech.mp3"), voice="bf_emma")
    print("Saved speech.mp3")


if __name__ == "__main__":
    main()
