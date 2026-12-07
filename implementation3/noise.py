import numpy as np
from scipy.io import wavfile

class LMS:
    def __init__(self, N, mu):
        self.N, self.mu, self.w = N, mu, np.zeros(N)

    def run(self, d, x):
        d_pad = np.pad(d, (self.N - 1, 0))
        e = np.zeros(len(x))
        for n in range(len(x)):
            d_vec = d_pad[n : n + self.N][::-1]
            e[n] = x[n] - self.w @ d_vec
            self.w += self.mu * e[n] * d_vec
        return e

for i in [1, 2, 3]:
    fs, d = wavfile.read(f"noise_{i}.wav")
    _, x = wavfile.read(f"signal_and_noise_{i}.wav")
    out = LMS(N=64, mu=0.01).run(d / 32768.0, x / 32768.0)
    wavfile.write(f"cleaned_{i}.wav", fs, (out * 32767).astype(np.int16))
