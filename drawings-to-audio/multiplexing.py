"""place 3 periodic x/y signals in separate frequency bands"""

import numpy as np

from sampling import sample_drawing

SAMPLE_RATE = 44100
LOOP_FREQUENCY = 50
BANDWIDTH = 1000
CARRIERS = (3000, 7000, 11000)
DURATION = 5


def encode_drawings(drawings):
    samples_per_loop = SAMPLE_RATE // LOOP_FREQUENCY
    num_samples = SAMPLE_RATE * DURATION
    time = np.arange(num_samples) / SAMPLE_RATE
    stereo = np.zeros((num_samples, 2))

    for points, carrier in zip(drawings, CARRIERS):
        loop = sample_drawing(points, samples_per_loop)

        # limit each drawing's bandwidth before shifting it, so bands don't overlap
        spectrum = np.fft.rfft(loop, axis=0)
        frequencies = np.fft.rfftfreq(samples_per_loop, 1 / SAMPLE_RATE)
        spectrum[frequencies > BANDWIDTH] = 0
        loop = np.fft.irfft(spectrum, n=samples_per_loop, axis=0)
        signal = np.tile(loop, (LOOP_FREQUENCY * DURATION, 1))

        # left stores x, right stores y. cosine modulation creates two sidebands
        stereo += signal * np.cos(2 * np.pi * carrier * time)[:, None]

    return stereo
