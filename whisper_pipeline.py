
import os
import librosa
from transformers import pipeline
import zipfile

def transcribe_directory(audio_dir):
    audio_files = sorted([f for f in os.listdir(audio_dir) if f.endswith('.mp3')])
    transcriber = pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-tiny",
        chunk_length_s=30,
        generate_kwargs={"language": "en"}
    )
    results = {}
    for filename in audio_files:
        audio_file, sr = librosa.load(os.path.join(audio_dir, filename), sr=16000)
        result = transcriber({"array": audio_file, "sampling_rate": sr}, return_timestamps=True)
        results[filename] = result["text"]
    return results
