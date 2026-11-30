from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Сначала завершите и запустите шаблон практики 13.
data_path = (
    Path(__file__).resolve().parents[1] / "l-13" / "bike_data.npz"
)
if not data_path.exists():
    raise FileNotFoundError(
        "Сначала запустите robust_influence.py из практики 13."
    )
with np.load(data_path, allow_pickle=False) as data:
    train_hours, test_hours = data["train_hours"], data["test_hours"]
    train_y, test_y = data["train_y"], data["test_y"]
    changed = data["changed"]
    delta = float(data["delta"])

def fit_squared(values):
    """Минимум средней квадратичной потери по c."""
    # TODO: используйте формулу для минимума J2.
    pass

def huber_gradient(c, values, delta):
    """Производная J_H'(c) по параметру c."""
    # TODO: перенесите формулу, полученную в практике 13.
    pass

def fit_huber(values, delta, eps=1e-3):
    """Ноль J_H' с погрешностью параметра <= eps."""
    # TODO: реализуйте поиск и условие остановки.
    pass

def mae(predictions, targets):
    """Средняя абсолютная ошибка на проверочных данных."""
    # TODO: используйте определение MAE из условия.
    pass

models = {}
for M in (0, 5000, 50000):
    damaged = train_y + M * changed
    squared, robust = np.empty(24), np.empty(24)
    for hour in range(24):
        group = damaged[train_hours == hour]
        squared[hour] = fit_squared(group)
        robust[hour] = fit_huber(group, delta)
    models[M] = (squared, robust)
    print(f"M = {M}")
    for index, name in enumerate(["Квадратичная", "Хьюбера"]):
        coefficients = models[M][index]
        predictions = coefficients[test_hours]
        error = mae(predictions, test_y)
        shift = np.max(np.abs(coefficients - models[0][index]))
        print(f"{name}: MAE = {error:.3f}; сдвиг = {shift:.3f}")

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
hours = np.arange(24)
for index, title in enumerate(["Квадратичная потеря", "Потеря Хьюбера"]):
    for M, coefficients in models.items():
        axes[index].plot(hours, coefficients[index], label=f"M = {M}")
    axes[index].set(
        xlabel="Час", ylabel="Прогноз числа поездок", title=title,
        xticks=np.arange(0, 24, 3),
    )
    axes[index].grid(True)
    axes[index].legend()
fig.tight_layout()
plt.show()
