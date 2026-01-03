import random
import numpy as np
import scipy.integrate as spi

def f(x):
    return x ** 2

# Межі 
a = 0
b = 2

# ---------- Метод Монте-Карло ----------
def monte_carlo_integration(func, a, b, n=1_000_000):
    x_rand = np.random.uniform(a, b, n)
    y_rand = func(x_rand)
    return (b - a) * np.mean(y_rand)

mc_result = monte_carlo_integration(f, a, b)

# ---------- Перевірка через quad ----------
quad_result, error = spi.quad(f, a, b)


print("Метод Монте-Карло:", mc_result)
print("Аналітичне / quad:", quad_result)
print("Абсолютна різниця:", abs(mc_result - quad_result))