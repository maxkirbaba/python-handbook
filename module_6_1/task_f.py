import numpy as np


def multiplication_matrix(n):
    a = np.arange(1, n + 1)
    return np.outer(a, a)