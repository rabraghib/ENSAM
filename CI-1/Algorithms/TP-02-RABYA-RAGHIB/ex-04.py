import main as m
import matplotlib.pyplot as plt
import random

# Ex 04 - 01
L = [random.randint(1, 1000) for i in range(m.testMax)]

# Ex 04 - 02 
def ajouterAuTas(heap, i):
  parentIndex = (i - 1) // 2
  while parentIndex >= 0 and heap[parentIndex] < heap[i]:
    heap[i], heap[parentIndex] = heap[parentIndex], heap[i]
    i = parentIndex
    parentIndex = (i - 1) // 2

def construireTasMax(L):
  n = len(L)
  for i in range(n):
    ajouterAuTas(L, i)
  return L


# Ex 04 - 03
def descenteEl(heap, i, n):
  left = 2 * i + 1
  right = 2 * i + 2
  maxIndex = i
  if left < n and heap[left] > heap[maxIndex]:
    maxIndex = left
  if right < n and heap[right] > heap[maxIndex]:
    maxIndex = right
  if maxIndex != i:
    heap[i], heap[maxIndex] = heap[maxIndex], heap[i]
    descenteEl(heap, maxIndex, n)

def triParTas(L):
  n = len(L)
  heap = construireTasMax(L)
  for i in range(n - 1, 0, -1):
    heap[i], heap[0] = heap[0], heap[i]
    descenteEl(heap, 0, i)
  return heap

# Ex 04 - 04
plt.plot()
plt.title("Tri par Tas Max")
m.plotTime(lambda n: triParTas(L[:n]))


# Ex 04 - 05
def ajouterAuTasMin(heap, i):
  parentIndex = (i - 1) // 2
  while parentIndex >= 0 and heap[parentIndex] > heap[i]:
    heap[i], heap[parentIndex] = heap[parentIndex], heap[i]
    i = parentIndex
    parentIndex = (i - 1) // 2

def construireTasMin(L):
  n = len(L)
  for i in range(n):
    ajouterAuTasMin(L, i)
  return L

def descenteElMin(heap, i, n):
  left = 2 * i + 1
  right = 2 * i + 2
  minIndex = i
  if left < n and heap[left] < heap[minIndex]:
    minIndex = left
  if right < n and heap[right] < heap[minIndex]:
    minIndex = right
  if minIndex != i:
    heap[i], heap[minIndex] = heap[minIndex], heap[i]
    descenteElMin(heap, minIndex, n)

def triParTasMin(L):
  n = len(L)
  heap = construireTasMin(L)
  for i in range(n - 1, 0, -1):
    heap[i], heap[0] = heap[0], heap[i]
    descenteElMin(heap, 0, i)
  heap = heap[::-1]
  return heap

plt.plot()
plt.title("Tri par Tas Min")
m.plotTime(lambda n: triParTasMin(L[:n]))
