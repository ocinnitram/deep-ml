import numpy as np
def typos(a, b):
    # a: the word that was typed, e.g. "kiten"
    # b: a dictionary word to compare it with, e.g. "kitten"
    # return the fewest single-letter fixes (replace one letter, insert one, or delete one) that turn a into b

    if not a:
        return len(b)
    if not b:
        return len(a)

    # If the first letters match, no fix is needed—move on to the rest of both words
    if a[0] == b[0]:
        return typos(a[1:], b[1:])

    # Otherwise, try all 3 fixes (each costs 1) and take the minimum
    replace = 1 + typos(a[1:], b[1:])
    insert  = 1 + typos(a, b[1:])
    delete  = 1 + typos(a[1:], b)

    return min(replace, insert, delete)
