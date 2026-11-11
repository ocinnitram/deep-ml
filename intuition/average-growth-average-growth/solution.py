import numpy as np
def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    np_factors = np.array(factors)

    typ = (np.prod(np_factors))**(1/np_factors.size)

    return typ