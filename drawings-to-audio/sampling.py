"""turn a mouse path into one evenly sampled drawing loop"""

import numpy as np


def sample_drawing(points, num_samples):
    points = np.asarray(points, dtype=float)

    # close the path and remove repeated consecutive points
    points = np.vstack((points, points[0]))
    lengths = np.linalg.norm(np.diff(points, axis=0), axis=1)
    points = points[np.r_[True, lengths > 0]]

    # equal distance steps make playback independent of mouse speed
    distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    positions = np.linspace(0, distance[-1], num_samples, endpoint=False)
    return np.column_stack([
        np.interp(positions, distance, points[:, axis]) for axis in range(2)
    ])
