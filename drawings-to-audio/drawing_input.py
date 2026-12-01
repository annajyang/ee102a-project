"""matplotlib window for drawing three paths and saving them"""

import matplotlib.pyplot as plt
from matplotlib.widgets import Button


class DrawingWindow:
    def __init__(self, on_save):
        self.on_save = on_save
        self.paths = [[], [], []]
        self.active = None
        self.figure, self.axes = plt.subplots(1, 3, figsize=(10, 4))
        self.figure.subplots_adjust(bottom=0.25, wspace=0.4)
        self.lines = []
        for index, axis in enumerate(self.axes):
            axis.set(title=f"Drawing {index + 1}", xlim=(-1, 1), ylim=(-1, 1))
            axis.set_xticks([-1, 0, 1])
            axis.set_yticks([-1, 0, 1])
            axis.set_aspect("equal")
            axis.grid(True)
            line, = axis.plot([], [], color="black")
            self.lines.append(line)

        self.save_button = Button(self.figure.add_axes([0.425, 0.12, 0.15, 0.07]), "Save WAV")
        self.save_button.on_clicked(self.save)
        self.figure.canvas.mpl_connect("button_press_event", self.press)
        self.figure.canvas.mpl_connect("motion_notify_event", self.move)
        self.figure.canvas.mpl_connect("button_release_event", self.release)

    def press(self, event):
        if event.button != 1 or event.inaxes not in self.axes:
            return
        self.active = list(self.axes).index(event.inaxes)
        self.paths[self.active] = []
        self.move(event)

    def move(self, event):
        if self.active is None or event.inaxes != self.axes[self.active]:
            return
        self.paths[self.active].append((event.xdata, event.ydata))
        self.lines[self.active].set_data(*zip(*self.paths[self.active]))
        self.figure.canvas.draw_idle()

    def release(self, event):
        self.active = None

    def save(self, event):
        self.on_save(self.paths)

    def show(self):
        plt.show()
