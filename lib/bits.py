from functools import reduce

def bits_create(items):
    items = sorted(set(items))
    return {_: 2**i for i, _ in enumerate(items)}

def bits_issuperset(a, b):
    # a is superset b
    return a & b == b

def bits_or(L):
    return reduce(int.__or__, L)
