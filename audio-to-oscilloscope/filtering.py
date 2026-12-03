"""shift each drawing back to baseband and remove the other frequencies"""

import numpy as np

BANDWIDTH = 1000
CARRIERS = (3000, 7000, 11000)
LOOP_FREQUENCY = 50


def decode_drawings(audio, sample_rate):
    time = np.arange(len(audio)) / sample_rate
    frequencies = np.fft.rfftfreq(len(audio), 1 / sample_rate)
    drawings = []

    for carrier in CARRIERS:
        # shift the selected drawing to zero frequency on both channels
        signal = audio * (2 * np.cos(2 * np.pi * carrier * time))[:, None]

        # keep only the drawing's baseband frequencies
        spectrum = np.fft.rfft(signal, axis=0)
        spectrum[frequencies > BANDWIDTH] = 0
        signal = np.fft.irfft(spectrum, n=len(audio), axis=0)

        # one loop contains the whole drawing
        drawings.append(signal[:sample_rate // LOOP_FREQUENCY])

    return drawings
