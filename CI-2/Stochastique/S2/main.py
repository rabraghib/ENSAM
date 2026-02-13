import random
import math

print()

def uniforme(n):
    u = random.random()
    return math.floor(n*u + 1)

n= 10
L = [uniforme(n) for i in range(n)]
print("uniforme: ", L)
print()

# -----------------------------------------------------------------

def bernoulli1(p):
    return 1 if random.random() < p else 0

def bernoulli2(k, p):
    y = [random.random() for _ in range(k)]
    return [(1 if x < p else 0) for x in y]


print("bernoulli1: ", bernoulli1(0.8))
print("bernoulli2: ", bernoulli2(10, 0.8))

print()

# -----------------------------------------------------------------

def binomiale(n,p):
    return sum(bernoulli2(n,p))

print("binomiale: ", binomiale(10, 0.8))
print()


# -----------------------------------------------------------------

def geometrique1(p):
    return 1 + math.floor( math.log(random.random()) / math.log(1-p) )

def geometrique2(p):
    i = 1
    while random.random() > p:
        i += 1
    return i

print("geometrique1: ", geometrique1(0.5))
print("geometrique2: ", geometrique2(0.5))

print()

# -----------------------------------------------------------------

def uniforme2(a,b):
    return a+(b-a)* random.random()

print("uniforme2: ", uniforme2(1,3))


print()

# -----------------------------------------------------------------


def boxmuller():
    r = math.sqrt(-2 * math.log(random.random()))
    t = 2 * math.pi * random.random()
    return r * math.cos(t), r * math.sin(t)

def simulate_normal_trials(k, mu, sigma):
    return [mu + sigma * boxmuller()[0] for _ in range(k)]

import matplotlib.pyplot as plt

data = simulate_normal_trials(10000000, 0, 1)
plt.hist(data, bins=30, density=True)
plt.title('Histogram of Simulated Normal Trials')
plt.xlabel('Value')
plt.ylabel('Density')
plt.show()


print()

# -----------------------------------------------------------------

import numpy as np

def myrexp(n, lambda_param):
    u = np.random.uniform(0, 1, n)
    return -np.log(u) / lambda_param

lambda_val = 5
x = myrexp(500, lambda_val)

plt.hist(x, bins=30, density=True)
plt.show()


def myrexp2(n):
    u = np.random.uniform(0, 1, n)
    return np.tan(math.pi * (u - 1/2))

x2 = myrexp2(10)

plt.hist(x2, bins=30, density=True)

plt.show()

# -----------------------------------------------------------------


def Weibull(n, a):
    u = np.random.uniform(0, 1, n)
    return np.pow(-np.log(u), 1/a)

x5 = Weibull(1000, 2)

plt.hist(x5, bins=30, density=True)
plt.show()

# # -----------------------------------------------------------------

def invRayleigh(n):
    u = np.random.uniform(0, 1, n)
    x = np.sqrt(-2 * np.log(u))
    return x

x3 = invRayleigh(10)
plt.hist(x3, bins=30, density=True)

x = np.linspace(0, 5, 100)
y = (x / 1**2) * np.exp(-x**2 / (2 * 1**2))
plt.plot(x, y, label='Rayleigh Distribution')

plt.show()