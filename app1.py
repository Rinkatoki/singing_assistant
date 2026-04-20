import librosa
import numpy as np

# Load recorded audio
y, sr = librosa.load("voice_input.wav", sr=44100)

# Pitch extraction using pYIN
f0, voiced_flag, voiced_probs = librosa.pyin(
    y,
    fmin=librosa.note_to_hz('C2'),
    fmax=librosa.note_to_hz('C7')
)

# Remove unvoiced frames
pitch_values = f0[~np.isnan(f0)]

# Average pitch (for steady note practice)
avg_pitch = np.mean(pitch_values)


target_note = "A4"
target_freq = librosa.note_to_hz(target_note)

note = librosa.hz_to_note(avg_pitch)
print("Detected Note:", note)

#cents_diff = librosa.hz_to_cents(avg_pitch, ref=target_freq)
cents_diff = 1200 * np.log2(avg_pitch / target_freq)

#computation
def pitch_feedback(cents):
    if abs(cents) <= 15:
        return "Correct note 🎯"
    elif cents > 15:
        return "Too high 🔼"
    else:
        return "Too low 🔽"

print("Target Note :", target_note)

print("Detected Hz :", round(avg_pitch, 2))
print("Target Hz :", target_freq)
#print("Detected Note:", librosa.hz_to_note(avg_pitch))
print("Feedback    :", pitch_feedback(cents_diff))


#print(f"Average Pitch: {avg_pitch:.2f} Hz")
