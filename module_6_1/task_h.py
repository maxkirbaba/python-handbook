import numpy as np


def snake(m, n, direction="H"):
    a = np.arange(1, n * m + 1, dtype="int16")
    if direction == "H":
        a_h = a.reshape((n, m))
        a_h[1::2, ::] = a_h[1::2, ::-1]
        return a_h
    if direction == "V":
        a_v = a.reshape((m, n))
        a_v[1::2, ::] = a_v[1::2, ::-1]
        return np.transpose(a_v)


print(snake(5, 3, direction="V"))
