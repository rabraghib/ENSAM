def methodRectangles(f, a, b, n):
    h = (b - a) / n
    result = 0
    for i in range(n):
      # Left
      result += f(a + i * h)
      # Right
      # result += f(a + (i + 1) * h)
      # Middle
      # result += f(a + (i + 0.5) * h)
    result *= h
    return result

def methodTrapezes(f, a, b, n):
    h = (b - a) / n
    result = (f(a) + f(b)) / 2
    for i in range(1, n):
      result += f(a + i * h)
    result *= h
    return result

def methodSimpson(f, a, b, n):
    h = (b - a) / n
    result = f(a) + f(b)
    for i in range(1, n):
      result += 2 * f(a + i * h)
    for i in range(0, n):
      result += 4 * f(a + (i + 0.5) * h)
    result *= h / 6
    return result

def f(x):
    return x

print(methodTrapezes(f, 0, 1, 100))


