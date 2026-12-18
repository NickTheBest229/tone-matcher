import librosa
import numpy as np


def band_db(y, sr, low, high):
    s = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)
    power = s **2
    mask = (freqs >= low) & (freqs < high)
    band = power[mask].sum()
    total = power.sum()
    db = 10 * np.log10(band / total)
    return db



y, sr = librosa.load("test.wav", sr=44100, mono=True)
print(len(y), sr)

print("bass", band_db(y, sr, 80, 250))
print("mids", band_db(y, sr, 500, 2000))
print("highs", band_db(y, sr, 3000, 6000))

