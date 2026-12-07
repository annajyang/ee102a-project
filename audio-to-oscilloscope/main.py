"""read a stereo wav and display its three drawings"""

from display import show_drawings
from filtering import decode_drawings
from wav_input import read_wav


def main():
    sample_rate, audio = read_wav("drawings.wav")

    # Code for demoing Aliasing
    
    # NEW_RATE = 14700   # 14700 best for showing aliasing

    # if sample_rate % NEW_RATE != 0:
    #     raise ValueError(f"NEW_RATE must divide {sample_rate} evenly")
    # step = sample_rate // NEW_RATE
    # audio = audio[::step]
    # sample_rate = NEW_RATE

    drawings = decode_drawings(audio, sample_rate)
    show_drawings(drawings, audio, sample_rate)


if __name__ == "__main__":
    main()
