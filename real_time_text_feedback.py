import sounddevice as sd
import numpy as np
import librosa

fs = 44100
frame_size = 2048
target_note = "D4"
target_freq = librosa.note_to_hz(target_note)

def audio_callback(indata, frames, time, status):
    if status:
        print(status)

    audio = indata[:, 0]  # mono

    # Pitch detection
    f0, _, _ = librosa.pyin(
        audio,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C7"),
        sr=fs
    )

    pitch = f0[~np.isnan(f0)]

    if len(pitch) == 0:
        print("🎤 Silence")
        return

    avg_pitch = np.mean(pitch)

    # Cents calculation (manual – correct for librosa 0.11)
    cents = 1200 * np.log2(avg_pitch / target_freq)

    if abs(cents) <= 15:
        feedback = "🟢 Perfect"
    elif cents > 15:
        feedback = "🔼 Too High"
    else:
        feedback = "🔽 Too Low"

    print(f"{feedback} | {avg_pitch:.1f} Hz")

with sd.InputStream(
    samplerate=fs,
    channels=1,
    blocksize=frame_size,
    callback=audio_callback
):
    print("🎤 Sing now (Ctrl+C to stop)")
    while True:
        pass
