import numpy as np
import matplotlib.pyplot as plt

def invRayleigh(n):
    u = np.random.uniform(0, 1, n)
    x = np.sqrt(-2 * np.log(u))
    return x

x3 = invRayleigh(100000)
plt.hist(x3, bins=30, density=True)

x = np.linspace(0, 5, 100)
y = (x / 1**2) * np.exp(-x**2 / (2 * 1**2))
plt.plot(x, y, label='Rayleigh Distribution')

plt.show()