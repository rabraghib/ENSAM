from math import sin, cos, exp, pi
import matplotlib.pyplot as plt
import numpy as np

def lagrange(x_values, y_values, x):
    result = 0
    for i in range(len(y_values)):
        p = 1
        for j in range(len(x_values)):
            if i != j:
                p *= (x - x_values[j]) / (x_values[i] - x_values[j])
        result += y_values[i] * p
    return result

def newton(x_values, y_values, x):
  n = len(x_values)
  result = y_values[0]
  for i in range(1, n):
    p = 1
    for j in range(i):
      p *= (x - x_values[j])
    result += p * dividedDifference(x_values, y_values, i)
  return result

def dividedDifference(x_values, y_values, n):
  if n == 1:
    return (y_values[1] - y_values[0]) / (x_values[1] - x_values[0])
  return (
    dividedDifference(x_values[1:], y_values[1:], n - 1)
    - dividedDifference(x_values[:-1], y_values[:-1], n - 1)
  ) / (x_values[n] - x_values[0])


def f(x):
  return sin(x) + cos(x) / exp(x)

x = np.linspace(0, pi / 2, 100)
y = [f(x) for x in x]

# for 3, 6, 9 points
for i in range(3):
  numberPoints = (i+1)*3
  # Points d interpolation
  x_values = [ 2*(pi / numberPoints) * j for j in range(numberPoints)]
  y_values = [f(x) for x in x_values]
  # Visualization 
  y_interpolation = [lagrange(x_values, y_values, x) for x in x]
  color = "black" if numberPoints == 9 else None
  plt.plot(x, y_interpolation, label="Interpo (" + str(numberPoints) + "pts)", color=color)


plt.plot(x, y, label="f(x)=sin(x) + cos(x)/exp(x)", linestyle='dashed', linewidth=1, color="red")

plt.legend()
plt.show()
