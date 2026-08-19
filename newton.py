def f(x):
    return x **2

def first_deriv(x, eps):
    return (f(x+eps) - f(x) )/eps

def second_deriv(x, eps):
    return (first_deriv(x+eps, eps ) - first_deriv(x, eps))/eps

def newton(x, threshold):
    diff = threshold+1
    eps = 0.0001
    while abs(diff) >threshold:
        x_new = x - first_deriv(x, eps)/second_deriv(x, eps)
        diff = x_new - x
        x = x_new
    return x

newton(2, 0.0001)import numpy as np