import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    
    positions = np.arange(values.shape[1])

    length_col = lengths.reshape(lengths.size,1)

    mask = positions < length_col

    return values*mask