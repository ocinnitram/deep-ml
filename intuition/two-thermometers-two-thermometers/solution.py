import numpy as np
def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature

    np_readings = np.array(readings)
    np_wobbles = np.array(wobbles) # std

    sum_weights = np.sum(1/np.square(np_wobbles))

    np_weighted_readings = (1/np.square(np_wobbles)) / (sum_weights) * np_readings

    return np.sum(np_weighted_readings)
    
