def dichotomy(f, a, b, epsilon):
    while abs(b - a) > epsilon:
        m = (a + b) / 2
        if f(m) * f(a) < 0:
            b = m
        else:
            a = m
    return (a + b) / 2

def newton(f, df, x0, epsilon):
    x = x0
    while abs(f(x)) > epsilon:
        x = x - f(x) / df(x)
    return x

def point_fixe(g, x0, epsilon):
    x = x0
    while abs(g(x) - x) > epsilon:
        x = g(x)
    return x
