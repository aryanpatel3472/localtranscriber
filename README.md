# Local Transcriber

Local system-audio transcription using `faster-whisper` and `soundcard`.

## Project Structure

```text
local-transcriber/
  src/
    live_transcriber.py        # Main live transcription script
  scripts/
    test_audio.py              # Audio capture and transcription diagnostic
  recordings/
    .gitkeep                   # Keeps the folder in git
  requirements.txt
  .gitignore
  README.md
```

Audio recordings and generated WAV files are kept out of git.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

Start live transcription:

```powershell
python .\src\live_transcriber.py
```

Run the audio diagnostic:

```powershell
python .\scripts\test_audio.py
```

The diagnostic script writes `debug_audio.wav` in the current working directory.

## Push To GitHub

```powershell
git commit -m "Initial project structure"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/local-transcriber.git
git push -u origin main
```
