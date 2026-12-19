# 🎙️ Batch Speech-to-Text Pipeline (Whisper-Tiny)

An automated, high-performance batch transcription CLI tool designed to sequentially process raw `.mp3` audio files and generate clean text transcripts utilizing OpenAI's **Whisper-Tiny** model.

## 🚀 Features
- 📁 **Automated Batching:** Automatically scans and processes all `.mp3` files in a given directory.
- 🧠 **Whisper Engine:** Implements the robust `openai/whisper-tiny` model optimized for English audio.
- ⏱️ **Timestamp Chunking:** Built-in 30-second sliding window chunking to comfortably handle long-form audio tracks.
- 📊 **Signal Preprocessing:** Normalizes and resamples audio buffers down to a high-fidelity 16kHz sample rate using `librosa` before inference.

---

## 🛠️ Setup & Installation

Ensure you have Python 3.8+ installed, then set up the required speech, signal processing, and modeling libraries:

```bash
pip install transformers torch librosa accelerate
```

*Note: If you run this on your local machine, make sure you have `ffmpeg` installed to handle audio decoding formats properly.*

---

## 💻 CLI Usage

Place your audio files (e.g., `.mp3` tracks) in a directory and run the engine:

### 1. Default Directory (Current Folder)
```bash
python whisper_pipeline.py
```

### 2. Specific Subfolder
```bash
python whisper_pipeline.py --dir ./album_tracks
```

---

## 🔧 Script Architecture

The utility accepts input folders via `argparse`, sets up a Transformers context pipeline, and loops through files systematically:
```python
# Execution entrypoint flow:
# 1. Parse Directory -> 2. Find MP3 files -> 3. Load with Librosa -> 4. Run Whisper -> 5. Output Lyric Files
```