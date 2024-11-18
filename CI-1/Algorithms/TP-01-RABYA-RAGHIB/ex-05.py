import numpy as np

def TrPascal(N, MP):
  for i in range(N + 1):
    if MP[i, 0] != 1 or MP[i, i] != 1:
      return 0
    for j in range(1, i):
      if MP[i, j] != MP[i - 1, j - 1] + MP[i - 1, j]:
        return 0
  return 1

MP = np.array([
  [1, 0, 0, 0, 0, 0],
  [1, 1, 0, 0, 0, 0],
  [1, 2, 1, 0, 0, 0],
  [1, 3, 3, 1, 0, 0],
  [1, 4, 6, 4, 1, 0],
  [1, 5, 10, 10, 5, 1]
])

print(TrPascal(MP.shape[0] - 1, MP))
