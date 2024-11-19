import time
import numpy as np
import matplotlib.pyplot as plt


tests=(100, 1000, 5000, 8000, 10_000, 20_000, 40_000, 60_000, 80_000, 100_000)
testMax = tests[-1]

def timeToRun(fn, n):
  times = []
  for i in range(10):
    start = time.time()
    fn(n)
    end = time.time()
    times.append(end - start)
  return sum(times) / len(times)

  
def plotTime(fn):
  x = list(tests)
  times = []
  for n in tests:
    times.append(timeToRun(fn, n))

  plt.ylabel("Temps d'execution")
  plt.xlabel("Taille de la liste")
  
  # plt.plot(x, times, label="T")
  # plt.plot(
  #   x,
  #   [ times[i] / (np.log(x[i])) for i in range(len(tests)) ],
  #   label="T/log(n)"
  # )
  plt.plot(
    x,
    [ times[i] / x[i] for i in range(len(tests)) ],
    label="T/n"
  )

  plt.plot(
    x,
    [ times[i] / (x[i]*np.log(x[i])) for i in range(len(tests)) ],
    label="T/nlog(n)"
  )
  plt.plot(
    x,
    [ times[i] / (x[i]*x[i]) for i in range(len(tests)) ],
    label="T/n^2"
  )

  plt.legend()
  plt.show()
