import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    np_value = np.array(value)
    np_readings = np.array(readings)

    other_readings = np.delete(np_readings, np.where(np_readings == np_value))
    median = np.median(other_readings)

    gap = np_value - median

    return gap/np.std(other_readings)
