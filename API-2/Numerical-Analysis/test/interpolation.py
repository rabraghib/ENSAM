import numpy as np
import matplotlib.pyplot as plt

def lagrange(x_values, y_values, x):
    result = 0
    for i in range(len(y_values)):
        p = 1
        for j in range(len(x_values)):
            if i != j:
                p *= (x - x_values[j]) / (x_values[i] - x_values[j])
        result += y_values[i] * p
    return result

x_values = [0.25,0.5,0.75,1]
y_values = [8,15,25,37]

x = np.linspace(0, 2, 100)
y = [lagrange(x_values, y_values, xi) for xi in x]

plt.plot(x, y, label="R=f(L)", linewidth=1, color="red")
plt.scatter(x_values, y_values, color="blue", label="Points donnés")
plt.xlabel("Longueur (m)")
plt.ylabel("Resistance (mΩ)")
plt.show()
