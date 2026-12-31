import time
import wave
import numpy as np
import soundcard as sc
from faster_whisper import WhisperModel


print("=== AUDIO DIAGNOSTIC TEST ===")

# --------------------------------------------------
# 1. Load model
# --------------------------------------------------

print("\nLoading Whisper base model...")

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

print("✅ Whisper loaded!")


# --------------------------------------------------
# 2. Get system audio
# --------------------------------------------------

speaker = sc.default_speaker()

loopback = sc.get_microphone(
    speaker.name,
    include_loopback=True
)

print(f"\nAudio source: {loopback}")

print("\nStarting in 3 seconds...")
time.sleep(3)

print("🔴 RECORDING FOR 15 SECONDS")
print("👉 Play a CLEAR ENGLISH video now!")


# --------------------------------------------------
# 3. Capture
# --------------------------------------------------

with loopback.recorder(
    samplerate=16000,
    channels=1
) as recorder:

    audio = recorder.record(
        numframes=16000 * 15
    )


print("\n✅ Audio captured!")
print(f"Audio shape: {audio.shape}")


# --------------------------------------------------
# 4. Convert audio
# --------------------------------------------------

audio = np.asarray(audio, dtype=np.float32)
audio = audio.flatten()

print(f"Min: {audio.min():.4f}")
print(f"Max: {audio.max():.4f}")
print(f"RMS: {np.sqrt(np.mean(audio ** 2)):.6f}")


# --------------------------------------------------
# 5. Save WAV
# --------------------------------------------------

audio_int16 = np.int16(
    np.clip(audio, -1, 1) * 32767
)

with wave.open("debug_audio.wav", "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(16000)
    wav.writeframes(audio_int16.tobytes())

print("\n💾 Saved: debug_audio.wav")


# --------------------------------------------------
# 6. Transcribe - AUTO LANGUAGE
# --------------------------------------------------

print("\n🧠 Transcribing with AUTO language...")

segments, info = model.transcribe(
    audio,
    beam_size=5,
    vad_filter=False,
    condition_on_previous_text=False
)

segments = list(segments)

print("\n=== AUTO RESULT ===")
print(f"Language: {info.language}")
print(f"Probability: {info.language_probability:.2f}")

for segment in segments:
    print(
        f"[{segment.start:.1f}s → {segment.end:.1f}s]"
        f" {segment.text}"
    )


# --------------------------------------------------
# 7. Force English
# --------------------------------------------------

print("\n🧠 Transcribing with ENGLISH forced...")

segments, info = model.transcribe(
    audio,
    language="en",
    beam_size=5,
    vad_filter=False,
    condition_on_previous_text=False
)

segments = list(segments)

print("\n=== ENGLISH RESULT ===")

for segment in segments:
    print(
        f"[{segment.start:.1f}s → {segment.end:.1f}s]"
        f" {segment.text}"
    )

print("\n==============================")
print("DIAGNOSTIC COMPLETE")
print("==============================")