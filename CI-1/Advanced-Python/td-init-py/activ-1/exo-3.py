def som(a, b=0, *args, negative=False, **kwargs):
    if negative:
        return sum(args)
    else:
        return sum(x for x in args if x >= 0)
def select(x):
    return x < 10
l1 = [13, 10, 2, 5, 1, 9]
print(som(1, 2))  # Output: 3
print(som(4))  # Output: 4
print(som(3, 5, 2))  # Output: 10
print(som(1, -2, 3, negative=False))  # Output: 4
print(som(1, -2, 3, negative=True))  # Output: 2
print(som(a=1, b=2, c=3))  # Output: {'c': 3, 'b': 2, 'a': 1}
l2 = list(filter(select, l1))
print(l2)  # Output: [2, 5, 1]
l2 = list(filter(lambda x: x < 10, l1))
print(l2)  # Output: [2, 5, 1]