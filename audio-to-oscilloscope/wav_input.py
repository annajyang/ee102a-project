"""read the encoder's 16-bit stereo wav"""

from scipy.io import wavfile


def read_wav(path):
    sample_rate, audio = wavfile.read(path)
    return sample_rate, audio.astype(float) / 32767
