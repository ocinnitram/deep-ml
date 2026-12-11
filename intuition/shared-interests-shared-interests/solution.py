import numpy as np
def overlap(likes_a, likes_b):
    # likes_a, likes_b: what each person is into, e.g. ["chess", "jazz"]
    # return how much their interests overlap: 0 = nothing, 1 = identical
    
    np_likes_a = np.asarray(likes_a)
    np_likes_b = np.asarray(likes_b)

    return np.intersect1d(np_likes_a, np_likes_b).size/ np.union1d(np_likes_a, np_likes_b).size