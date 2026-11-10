import numpy as np
def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    np_salaries = np.array(salaries)

    median = np.median(np_salaries)

    return median
