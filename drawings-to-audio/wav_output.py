"""export x/y audio as a normalized, 16-bit stereo wav"""

import numpy as np
from scipy.io import wavfile


def save_wav(path, stereo, sample_rate):
    stereo = stereo * (0.95 / np.max(np.abs(stereo)))
    pcm = np.round(stereo * 32767).astype(np.int16)
    wavfile.write(path, sample_rate, pcm)
