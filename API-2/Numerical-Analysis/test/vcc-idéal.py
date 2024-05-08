import numpy as np
import matplotlib.pyplot as plt

k=0.1
Ve=100e-6
R=37e-3
i=1e-3

def f(x):
  return k*x*(Ve-i*R)-Ve

def df(x):
  return k*(Ve-i*R)

def newton(f, df, x0, epsilon):
  x = x0
  while abs(f(x)) > epsilon:
      x = x - f(x) / df(x)
  return x

print('La solution de l\'équation est: ', newton(f, df, 20, 1e-6))
