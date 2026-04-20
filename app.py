import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

fs = 44100          # Sample rate
duration = 5        # seconds

print("Start singing...")
audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
sd.wait()
print("Recording finished")

# Flatten to 1D array
audio = audio.flatten()

# Save (optional, useful for debugging)
write("voice_input.wav", fs, audio)
