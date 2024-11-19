import main as m
import matplotlib.pyplot as plt
import random

L = [random.randint(1, 1000) for i in range(m.testMax)]

def Fusion(L1, L2):
  L = []
  i = 0
  j = 0
  while i < len(L1) and j < len(L2):
    if L1[i] < L2[j]:
      L.append(L1[i])
      i = i + 1
    else:
      L.append(L2[j])
      j = j + 1

  while i < len(L1):
    L.append(L1[i])
    i = i + 1
  while j < len(L2):
    L.append(L2[j])
    j = j + 1
  
  return L

def TriFusion(L):
  if len(L) <= 1:
    return L
  m = len(L) // 2
  L1 = TriFusion(L[:m])
  L2 = TriFusion(L[m:])
  return Fusion(L1, L2)

  
plt.plot()
plt.title("Tri par insertion")
m.plotTime(lambda n: TriFusion(L[:n]))