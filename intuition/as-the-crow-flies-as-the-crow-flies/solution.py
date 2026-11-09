import numpy as np

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    a_np = np.array(a)
    b_np = np.array(b)

    sqr = 0
    for i in range(a_np.size):
        sqr += np.square(b_np[i]-a_np[i])
    
    dist = np.sqrt(sqr)
    
    return dist
