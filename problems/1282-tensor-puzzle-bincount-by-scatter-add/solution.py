import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    out = np.zeros(n_bins, dtype=np.int32)
    np.add.at(out, a, 1)

    # for i in range(a.shape[0]):
    #     out[a[i]] += 1

    return out

