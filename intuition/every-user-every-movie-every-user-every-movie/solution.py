import numpy as np
def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    
    np_movies = np.array(movies)
    np_tastes = np.array(tastes)

    # take each row of tastes and dot it with movies row each get own column
    return np.dot(np_movies, np_tastes[:,]) 





