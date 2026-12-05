def fwd(f, x, h):
    return (f(x + h) - f(x)) / h

def bwd(f, x, h):
    return (f(x) - f(x - h)) / h

def cen(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)
