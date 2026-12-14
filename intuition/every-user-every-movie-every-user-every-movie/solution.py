def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    table = []
    for i in range(len(movies)):
        row = []
        for j in range(len(tastes[0])):
            counter = 0
            for k in range(len(movies[0])):
                counter += movies[i][k] * tastes[k][j]
            row.append(counter)
        table.append(row)
    return table

