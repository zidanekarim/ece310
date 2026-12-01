import numpy as np
import matplotlib
matplotlib.use('QtAgg') 

import matplotlib.pyplot as plt
import scipy
import scipy.signal as signal
from utilities import plot_dtft
import soundfile
from scipy import signal
from scipy.io import wavfile

fs = 44100
s = 44100
N = 44100
n = np.arange(N)

x_440 = np.sin(2 * np.pi * 440 * n / fs)
x_660 = np.sin(2 * np.pi * 660 * n / fs)

# White noise: +1 or -1 with probability 1/2
rng = np.random.default_rng()
d = rng.choice([-1.0, 1.0], size=N)

y = x_440 + x_660 + d

def save_audio(filename, sig, rate=fs):
    sig_norm = sig / np.max(np.abs(sig)) * 0.8
    wavfile.write(filename, rate, (sig_norm * 32767).astype(np.int16))

save_audio("1_noisy_y.wav", y)

b_wide = signal.firwin(
    numtaps=4401,
    cutoff=[210, 4010],
    pass_zero=False,
    window=("kaiser", 3.0),
    fs=fs,
)
y_wide = signal.lfilter(b_wide, 1.0, y)
save_audio("2_filtered_wide.wav", y_wide)

b_narrow = signal.firwin(
    numtaps=4401,
    cutoff=[410, 690],
    pass_zero=False,
    window=("kaiser", 3.0),
    fs=fs,
)
y_narrow = signal.lfilter(b_narrow, 1.0, y)
save_audio("3_filtered_narrow.wav", y_narrow)

print("Audio files generated.")