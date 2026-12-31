import time
import wave

import pyaudiowpatch as pyaudio


# ==============================
# SETTINGS
# ==============================

CHUNK = 1024
RECORD_SECONDS = 30

OUTPUT_FILE = "recordings/loopback_test.wav"


# ==============================
# START
# ==============================

print("=== WASAPI LOOPBACK TEST ===")

p = pyaudio.PyAudio()


# ==============================
# FIND DEFAULT LOOPBACK DEVICE
# ==============================

try:
    loopback_device = p.get_default_wasapi_loopback()

except Exception as e:
    print("\n❌ Could not find default WASAPI loopback device.")
    print(f"Error: {e}")

    p.terminate()

    raise SystemExit(1)


# ==============================
# DEVICE INFORMATION
# ==============================

print("\nLoopback device:")

print(
    f"  Index:    {loopback_device['index']}"
)

print(
    f"  Name:     {loopback_device['name']}"
)

print(
    f"  Rate:     {loopback_device['defaultSampleRate']}"
)

print(
    f"  Channels: {loopback_device['maxInputChannels']}"
)


# ==============================
# AUDIO SETTINGS
# ==============================

sample_rate = int(
    loopback_device["defaultSampleRate"]
)

channels = int(
    loopback_device["maxInputChannels"]
)

sample_width = p.get_sample_size(
    pyaudio.paInt16
)


# ==============================
# OPEN STREAM
# ==============================

print("\nOpening audio stream...")

stream = p.open(
    format=pyaudio.paInt16,
    channels=channels,
    rate=sample_rate,
    input=True,
    input_device_index=loopback_device["index"],
    frames_per_buffer=CHUNK,
)


# ==============================
# RECORD
# ==============================

print("\n" + "=" * 55)
print("🔴 RECORDING SYSTEM AUDIO FOR 30 SECONDS")
print("👉 Play your lecture/video NOW!")
print("=" * 55)

frames = []

start_time = time.time()

try:

    total_chunks = int(
        sample_rate / CHUNK * RECORD_SECONDS
    )

    for _ in range(total_chunks):

        data = stream.read(
            CHUNK,
            exception_on_overflow=False
        )

        frames.append(data)


finally:

    stream.stop_stream()
    stream.close()
    p.terminate()


elapsed = time.time() - start_time


# ==============================
# SAVE WAV
# ==============================

with wave.open(
    OUTPUT_FILE,
    "wb"
) as wf:

    wf.setnchannels(channels)

    wf.setsampwidth(sample_width)

    wf.setframerate(sample_rate)

    wf.writeframes(
        b"".join(frames)
    )


# ==============================
# DONE
# ==============================

print("\n✅ Recording complete!")

print(f"⏱️ Recording time: {elapsed:.2f} seconds")

print(f"💾 Saved to: {OUTPUT_FILE}")

print("\n🎯 WASAPI loopback test finished.")