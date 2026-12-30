import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    n = len(a[0])
    m = len(b)
    if n != m:
        return -1
    A = np.array(a)
    B = np.array(b)
    c = A@B
    return c