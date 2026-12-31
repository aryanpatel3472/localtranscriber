import time
import numpy as np
import soundcard as sc
from faster_whisper import WhisperModel


# ==============================
# SETTINGS
# ==============================

MODEL_SIZE = "base"

SAMPLE_RATE = 16000
CHANNELS = 2

CHUNK_SECONDS = 8


# ==============================
# LOAD WHISPER
# ==============================

print("🧠 Loading Whisper model...")

model = WhisperModel(
    MODEL_SIZE,
    device="cpu",
    compute_type="int8"
)

print("✅ Whisper loaded!")


# ==============================
# AUDIO DEVICE
# ==============================

speaker = sc.default_speaker()

loopback = sc.get_microphone(
    speaker.name,
    include_loopback=True
)

print(f"🔊 Audio source: {loopback}")


# ==============================
# START
# ==============================

print("\nStarting in 3 seconds...")
time.sleep(3)

print("\n" + "=" * 60)
print("🔴 LIVE TRANSCRIPTION STARTED")
print("Play your lecture/video now.")
print("Press CTRL+C to stop.")
print("=" * 60 + "\n")


try:

    with loopback.recorder(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS
    ) as recorder:

        while True:

            # ------------------------------
            # Capture one chunk
            # ------------------------------

            audio = recorder.record(
                numframes=SAMPLE_RATE * CHUNK_SECONDS
            )

            audio = np.asarray(
                audio,
                dtype=np.float32
            )

            # ------------------------------
            # Stereo → Mono
            # ------------------------------

            if audio.ndim == 2:
                audio = np.mean(
                    audio,
                    axis=1
                )

            # ------------------------------
            # Transcribe
            # ------------------------------

            start_time = time.time()

            segments, info = model.transcribe(
                audio,
                beam_size=1,
                vad_filter=False,
                condition_on_previous_text=False,
                task="transcribe"
            )

            segments = list(segments)

            processing_time = (
                time.time() - start_time
            )

            # ------------------------------
            # Print result
            # ------------------------------

            for segment in segments:

                text = segment.text.strip()

                if text:
                    print(
                        f"[{segment.start:05.1f}s → "
                        f"{segment.end:05.1f}s] "
                        f"{text}"
                    )

            print(
                f"   ⚡ processed in "
                f"{processing_time:.2f}s\n"
            )


except KeyboardInterrupt:

    print("\n\n🛑 Transcription stopped.")

    print("Good job bro. 🎙️")


except Exception as e:

    print("\n❌ ERROR:")
    print(e)