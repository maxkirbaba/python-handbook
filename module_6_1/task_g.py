import numpy as np


def make_board(n):
    a = np.zeros((n, n), dtype="int8")
    a[::2, ::2] = 1
    a[1::2, 1::2] = 1
    return a


print(make_board(4))
