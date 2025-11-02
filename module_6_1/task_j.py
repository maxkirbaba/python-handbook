import numpy as np


def stairs(v):
    matrix = np.tile(v, (len(v), 1))
    for i in range(len(v)):
        matrix[i] = np.roll(matrix[i], i)
    return matrix

print(stairs(np.arange(5)))