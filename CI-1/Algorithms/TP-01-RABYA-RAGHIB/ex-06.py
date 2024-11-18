import numpy as np
import numpy as np

# Ex 6 - a
def ANTISYM(M):
    return np.all(np.equal(M.T, -M))

# Ex 06 - b
def is_diagonal(M):
    n = M.shape[0]
    return all(M[i, j] == 0 for i in range(n) for j in range(n) if i != j)

# Ex 06 - c
def HANKEL(M):
    n = M.shape[0]
    return all(M[i, j - 1] == M[i - 1, j] for i in range(1, n) for j in range(1, n))

M = np.array([[3, 7, -1, 2, 6],
              [7, -1, 2, 6, 18],
              [-1, 2, 6, 18, 4],
              [2, 6, 18, 4, -5],
              [6, 18, 4, -5, 125]])

print("ANTISYM(M) = ", ANTISYM(M))
print("is_diagonal(M) = ", is_diagonal(M))
print("HANKEL(M) = ", HANKEL(M))
