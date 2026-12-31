# PyInstaller spec: bundles the app and all its dependencies into one file.
# Build with: uv run --group build pyinstaller packaging/easyspeak.spec
from pathlib import Path

from PyInstaller.utils.hooks import collect_all, copy_metadata

datas, binaries, hiddenimports = [], [], []

# Packages PyInstaller can't fully follow by static analysis, because they load
# data files, shared libraries or compiled submodules at runtime.
for package in (
    "csvw",
    "en_core_web_sm",
    "espeakng_loader",
    "kernels",
    "kokoro",
    "language_tags",
    "misaki",
    "phonemizer",
    "segments",
    "spacy",
    "spacy_legacy",
    "thinc",
):
    # Test suites are dead weight in the executable.
    d, b, h = collect_all(package, filter_submodules=lambda name: ".tests" not in name)
    datas += d
    binaries += b
    hiddenimports += h

# spaCy finds its models and registered functions through package metadata.
for package in ("en_core_web_sm", "spacy", "spacy-legacy", "spacy-loggers", "thinc"):
    datas += copy_metadata(package)

a = Analysis(
    ["entry.py"],
    pathex=[str(Path(SPECPATH).parent / "src")],
    datas=datas,
    binaries=binaries,
    hiddenimports=hiddenimports,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    name="easyspeak",
    console=True,
    upx=False,
)
