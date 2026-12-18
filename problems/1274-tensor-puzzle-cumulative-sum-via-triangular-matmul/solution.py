import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    
    tril = np.tril(np.ones((a.size, a.size)))

    atril = a * tril

    out = np.sum(atril, axis = 1)
    return out
    