def g(x):
    return 1 / (1 - x)

def differences(f, a, h):
    left, mid, right = f(a - h), f(a), f(a + h)
    return (right - mid) / h, (right - left) / (2 * h)

print("    h |  |D+ - 1| |  |D0 - 1|")  # «\cmo{1}»
for k in range(1, 16):
    h = 10.0**(-k)
    dp, dc = differences(g, 0.0, h)
    row = f"{h:5.0e} | {abs(dp - 1):9.2e}"
    print(f"{row} | {abs(dc - 1):9.2e}")  # «\cmo{2--16}»