import numpy as np

def encode(color, all_colors):
    matches = np.where(np.asarray(all_colors) == color)[0]
    ndx = matches[0] if matches.size > 0 else -1

    vec = np.zeros(len(all_colors))
    if ndx >= 0:
        vec[ndx] = 1
    return vec   