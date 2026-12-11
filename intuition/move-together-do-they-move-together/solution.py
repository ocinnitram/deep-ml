import numpy as np
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    # pearson r coef
    np_xs = np.array(xs)
    np_ys = np.array(ys)

    xs_mean = np.mean(xs)
    ys_mean = np.mean(ys)

    num = np.sum((np_xs - xs_mean)*(np_ys - ys_mean))
    den = np.sqrt((np.sum((np_xs - xs_mean) **2)) * (np.sum((np_ys - ys_mean) **2)))

    return num/den