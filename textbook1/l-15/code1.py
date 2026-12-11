from fractions import Fraction

def quotient(a, b):
    # Списки одной длины; свободный коэффициент b ненулевой.
    q = []
    for k, ak in enumerate(a):
        known = sum(b[j] * q[k - j]
                    for j in range(1, k + 1))
        q.append((ak - known) / b[0])
    return q

n = 7
s = [Fraction(0)] * (n + 1)
c = s.copy()
c[0] = Fraction(1)

# Коэффициенты синуса и косинуса из s' = c и c' = -s:
for k in range(1, n + 1):
    s[k] = c[k - 1] / k
    c[k] = -s[k - 1] / k

q = quotient(s, c)
for k in range(1, n + 1, 2):
    print(f"a_{k} = {q[k]}")           # «\cmo{1--4}»

# Умножаем частное на знаменатель до того же порядка:
product = [sum(q[j] * c[k - j] for j in range(k + 1))
           for k in range(n + 1)]
print("Все коэффициенты совпали:", product == s)  # «\cmo{5}»