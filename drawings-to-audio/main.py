"""draw 3 shapes and export them as a stero wav"""

from drawing_input import DrawingWindow
from multiplexing import SAMPLE_RATE, encode_drawings
from wav_output import save_wav


def main():
    def export(drawings):
        audio = encode_drawings(drawings)
        save_wav("drawings.wav", audio, SAMPLE_RATE)

    window = DrawingWindow(export)
    window.show()


if __name__ == "__main__":
    main()
