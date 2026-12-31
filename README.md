# easyspeak

Type text, pick a voice, get an MP3. Speech is generated locally with
[Kokoro](https://huggingface.co/hexgrad/Kokoro-82M).

## Run from source

    uv run easyspeak

## Windows exe

`easyspeak.exe` is a single file that needs neither Python nor any other
dependency installed. The first run needs an internet connection to download the
voice model (about 330 MB), which is then cached in `%USERPROFILE%\.cache\huggingface`.
Startup takes a while, because the exe unpacks itself to a temporary folder each time.

The "Windows exe" GitHub Actions workflow builds and tests it on pull requests, on
`v*` tags and on demand. Download it from the `easyspeak-windows` artifact of a run.

To build it yourself, on Windows:

    uv run --group build pyinstaller packaging/easyspeak.spec

The result is `dist\easyspeak.exe`. Check it with `dist\easyspeak.exe --self-test`.
PyInstaller can't cross-compile: on Linux the same command makes a Linux executable.
