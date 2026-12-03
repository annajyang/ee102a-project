"""read a stereo wav and display its three drawings"""

from display import show_drawings
from filtering import decode_drawings
from wav_input import read_wav


def main():
    sample_rate, audio = read_wav("drawings.wav")
    drawings = decode_drawings(audio, sample_rate)
    show_drawings(drawings)


if __name__ == "__main__":
    main()
