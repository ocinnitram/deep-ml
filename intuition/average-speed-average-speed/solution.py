import numpy as np
def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    np_speeds = np.array(speeds)
    time = np.sum(1/np_speeds)

    return np_speeds.size/time

