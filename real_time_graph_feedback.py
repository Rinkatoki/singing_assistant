import sounddevice as sd
import numpy as np
import librosa
import matplotlib.pyplot as plt
from collections import deque

# Audio settings
fs = 44100
frame_size = 4096

# Pitch settings
target_note = "A4"
target_freq = librosa.note_to_hz(target_note)

# Store last N pitch values
history_len = 50
pitch_history = deque([np.nan]*history_len, maxlen=history_len)

# Setup plot
plt.ion()
fig, ax = plt.subplots()
line_pitch, = ax.plot(pitch_history, label="Your Pitch")
line_target, = ax.plot([target_freq]*history_len, 'r--', label="Target Pitch")

ax.set_ylim(200, 700)
ax.set_title("Real-Time Pitch Feedback")
ax.set_ylabel("Frequency (Hz)")
ax.set_xlabel("Time →")
ax.legend()


def audio_callback(indata, frames, time, status):
    audio = indata[:, 0]
    print("Audio level:", np.max(np.abs(audio)))
    # Volume gate (ignore silence)
    if np.max(np.abs(audio)) < 0.01:
        pitch_history.append(np.nan)
        return

    # Real-time pitch detection
    f0 = librosa.yin(
        audio,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C7"),
        sr=fs
    )

    pitch = np.mean(f0)

    pitch_history.append(pitch)

    line_pitch.set_ydata(pitch_history)
    line_target.set_ydata([target_freq] * history_len)

    fig.canvas.draw()
    fig.canvas.flush_events()

with sd.InputStream(
    samplerate=fs,
    channels=1,
    blocksize=frame_size,
    callback=audio_callback
):
    print("🎤 Sing now (Ctrl+C to stop)")
    while True:
        plt.pause(0.01)
