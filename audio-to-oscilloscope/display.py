"""plot the recovered x/y signals with checkboxes to select drawings"""

import matplotlib.pyplot as plt
from matplotlib.widgets import CheckButtons
import numpy as np


def show_drawings(drawings):
    figure, axis = plt.subplots(figsize=(7, 5))
    figure.subplots_adjust(left=0.3)
    limit = 1.1 * np.max(np.abs(drawings))
    axis.set(xlim=(-limit, limit), ylim=(-limit, limit))
    axis.set_aspect("equal")
    axis.grid(True)
    lines = []
    labels = [f"Signal {index + 1}" for index in range(len(drawings))]

    for label, drawing in zip(labels, drawings):
        drawing = np.vstack((drawing, drawing[0]))
        line, = axis.plot(drawing[:, 0], drawing[:, 1], label=label)
        lines.append(line)

    checkboxes = CheckButtons(figure.add_axes([0.03, 0.4, 0.2, 0.2]),
                              labels, [True] * len(lines))
    for label, line in zip(checkboxes.labels, lines):
        label.set_color(line.get_color())

    def toggle(label):
        line = lines[labels.index(label)]
        line.set_visible(not line.get_visible())
        figure.canvas.draw_idle()

    checkboxes.on_clicked(toggle)

    plt.show()
