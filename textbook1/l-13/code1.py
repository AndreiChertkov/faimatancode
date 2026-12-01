def loss(theta):
    return (2 * theta - 3)**2 / 2

def grad(theta):
    return 4 * theta - 6

print("     η | k |       θ_k |     L(θ_k)")  # «\cmo{1}»
for eta in (1 / 16, 3 / 8, 1 / 2, 3 / 4):
    theta = 1.0
    for k in range(1, 7):
        theta -= eta * grad(theta)
        if k in (1, 2, 6):
            row = f"{eta:6.4f} | {k} | {theta:9.5f}"
            print(f"{row} | {loss(theta):10.3e}")  # «\cmo{2--13}»