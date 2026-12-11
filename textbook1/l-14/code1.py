from math import ceil, cos, log, sin

eps = 1e-6
q = sin(1.0)

# Длина [0, 1] равна 1, поэтому достаточно q**n <= eps:
n = ceil(log(eps) / log(q))

print(f"Число шагов: {n}")                  # «\cmo{1}»
for k in (n - 1, n):
    print(f"q^{k} ≈ {q**k:.2e}")            # «\cmo{2--3}»

# Начинаем с x_0 = 0 и выполняем ровно n итераций:
x = 0.0
for _ in range(n):
    x = cos(x)

print(f"x_{n} ≈ {x:.12f}")                  # «\cmo{4}»