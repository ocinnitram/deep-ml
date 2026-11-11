import numpy as np
def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    np_scores = np.array(scores)
    np_weights = np.array(weights)

    sum_weights = np.sum(weights)
    frac = np_weights / sum_weights
    
    return np.dot(np_scores,frac)
