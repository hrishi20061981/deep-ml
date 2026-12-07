
import numpy as np

def online_simple_regression(xs, ys):
    n = 0
    mean_x = 0.0
    mean_y = 0.0
    Cxx = 0.0
    Cxy = 0.0
    results = []
    for x, y in zip(xs, ys):

        n_new = n + 1

        dx = x - mean_x
        dy = y - mean_y

        new_mean_x = mean_x + dx / n_new
        new_mean_y = mean_y + dy / n_new

        Cxx += dx * (x - new_mean_x)
        Cxy += dx * (y - new_mean_y)

        mean_x = new_mean_x
        mean_y = new_mean_y
        n = n_new

        if Cxx == 0:
            w1 = 0.0
        else:
            w1 = Cxy / Cxx

        w0 = mean_y - w1 * mean_x

        results.append([w0, w1])

    return np.array(results, dtype=float)
