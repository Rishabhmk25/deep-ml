def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    m = len(movies)
    n = len(taste)
    s = [0]*m
    for i in range(n):
        for j in range(m):
            s[j] += taste[i]*movies[j][i]
    return s
