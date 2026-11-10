import numpy as np

def edge(patch):
    # patch: 3x3 brightnesses (a numpy array)

    # 1. Horizontal gradient magnitude (dx)
    # Average change along x-axis across all 3 rows
    dx = (np.abs(patch[0][2] - patch[0][0]) +
          np.abs(patch[1][2] - patch[1][0]) +
          np.abs(patch[2][2] - patch[2][0])) / 6.0

    # 2. Vertical gradient magnitude (dy)
    # Average change along y-axis across all 3 columns
    dy = (np.abs(patch[2][0] - patch[0][0]) +
          np.abs(patch[2][1] - patch[0][1]) +
          np.abs(patch[2][2] - patch[0][2])) / 6.0

    # 3. Overall edge magnitude (Euclidean vector length)
    magnitude = np.sqrt(dx**2 + dy**2)

    return np.round(magnitude)