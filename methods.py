import math

def compute_order(errors):
    if len(errors) < 3:
        return None
    e_n1 = errors[-1]
    e_n = errors[-2]
    e_n_1 = errors[-3]
    if e_n == 0 or e_n_1 == 0:
        return None
    return math.log(e_n1 / e_n) / math.log(e_n / e_n_1)

def dichotomy(f, a, b, eps):
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    iterations = 0
    errors = []
    while abs(b - a) > eps:
        c = (a + b) / 2
        errors.append(abs(b - a))
        iterations += 1
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    order = compute_order(errors)
    return c, iterations, errors, order

def fixed_point(g, x0, eps, max_iter=1000):
    iterations = 0
    errors = []
    x = x0
    while iterations < max_iter:
        x_new = g(x)
        err = abs(x_new - x)
        errors.append(err)
        iterations += 1
        if err < eps:
            break
        x = x_new
    order = compute_order(errors)
    return x_new, iterations, errors, order

def newton(f, df, x0, eps, max_iter=1000):
    iterations = 0
    errors = []
    x = x0
    while iterations < max_iter:
        dfx = df(x)
        if dfx == 0:
            raise ZeroDivisionError("Derivative is zero")
        x_new = x - f(x) / dfx
        err = abs(x_new - x)
        errors.append(err)
        iterations += 1
        if err < eps:
            break
        x = x_new
    order = compute_order(errors)
    return x_new, iterations, errors, order
