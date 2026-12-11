import numpy as np
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    
    dist = np.linalg.norm(np.asarray(point, dtype=float) - np.asarray(known_points, dtype=float), axis=1)

    ndx = np.argmin(dist)

    return labels[ndx]