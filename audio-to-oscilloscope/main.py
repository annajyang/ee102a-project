"""read a stereo wav and display its three drawings"""

from display import show_drawings
from filtering import decode_drawings
from wav_input import read_wav


def main():
    sample_rate, audio = read_wav("drawings.wav")

    # Code for demoing Aliasing
    
"""read a stereo wav and display its three drawings"""

import numpy as np
from scipy.interpolate import interp1d

from display import show_drawings
from filtering import decode_drawings
from wav_input import read_wav


def main():
    sample_rate, audio = read_wav("drawings.wav")

    # Interpolation + Aliasing demo

    # NEW_RATE = 30000 
    # METHOD = "cubic"     # "nearest", "linear", "quadratic" or "cubic"

    # old_time = np.arange(len(audio)) / sample_rate
    # new_time = np.arange(0, old_time[-1], 1 / NEW_RATE)
    # audio = interp1d(old_time, audio, kind=METHOD, axis=0)(new_time)
    # sample_rate = NEW_RATE

    drawings = decode_drawings(audio, sample_rate)
    show_drawings(drawings, audio, sample_rate)


if __name__ == "__main__":
    main()

    drawings = decode_drawings(audio, sample_rate)
    show_drawings(drawings, audio, sample_rate)


if __name__ == "__main__":
    main()
