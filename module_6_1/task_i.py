import numpy as np


def rotate(matrix, angle):
    if angle == 90:
        return np.rot90(matrix, -1)
    if angle == 180:
        return np.rot90(np.rot90(matrix, -1), -1)
    if angle == 270:
        return np.rot90(matrix)
    if angle == 360:
        return matrix
    

print(rotate(np.arange(12).reshape(3, 4), 270))