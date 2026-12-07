"""plot the recovered x/y signals with checkboxes to select drawings"""

import matplotlib.pyplot as plt
from matplotlib.widgets import CheckButtons
import numpy as np
from scipy.signal import welch

from filtering import BANDWIDTH, CARRIERS


def show_drawings(drawings, audio, sample_rate):
    figure, (axis, spectrum_axis) = plt.subplots(
        2, 1, figsize=(7, 9), gridspec_kw={"height_ratios": [2, 1]})
    figure.subplots_adjust(left=0.3)
    limit = 1.1 * np.max(np.abs(drawings))
    axis.set(xlim=(-limit, limit), ylim=(-limit, limit))
    axis.set_aspect("equal")
    axis.grid(True)
    lines = []
    spans = []
    labels = [f"Signal {index + 1}" for index in range(len(drawings))]

    # power spectrum of the whole wav
    frequencies, power = welch(audio, fs=sample_rate, nperseg=4096, axis=0)
    spectrum_axis.plot(frequencies, 10 * np.log10(power.sum(axis=1) + 1e-12),
                       color="gray", linewidth=0.8)
    spectrum_axis.set(xlabel="Frequency (Hz)", ylabel="Power (dB)")
    spectrum_axis.grid(True)

    for label, drawing, carrier in zip(labels, drawings, CARRIERS):
        drawing = np.vstack((drawing, drawing[0]))
        line, = axis.plot(drawing[:, 0], drawing[:, 1], label=label)
        lines.append(line)
        # shade the band this drawing was filtered from
        spans.append(spectrum_axis.axvspan(carrier - BANDWIDTH, carrier + BANDWIDTH,
                                           color=line.get_color(), alpha=0.3))

    checkboxes = CheckButtons(figure.add_axes([0.03, 0.6, 0.2, 0.2]),
                              labels, [True] * len(lines))
    for label, line in zip(checkboxes.labels, lines):
        label.set_color(line.get_color())

    def toggle(label):
        index = labels.index(label)
        lines[index].set_visible(not lines[index].get_visible())
        spans[index].set_visible(not spans[index].get_visible())
        figure.canvas.draw_idle()

    checkboxes.on_clicked(toggle)

    plt.show()
