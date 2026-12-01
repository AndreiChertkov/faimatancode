import csv
import io
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import matplotlib.pyplot as plt
import numpy as np

# При первом запуске скачивается небольшой открытый набор UCI.
archive_path = Path(__file__).with_name("bike_sharing.zip")
url = (
    "https://archive.ics.uci.edu/static/public/275/"
    "bike+sharing+dataset.zip"
)
if not archive_path.exists():
    try:
        with urlopen(url, timeout=30) as response:
            archive = response.read()
    except OSError as error:
        raise RuntimeError(
            "Скачайте архив Bike Sharing с сайта UCI и сохраните "
            "рядом с программой как bike_sharing.zip."
        ) from error
    archive_path.write_bytes(archive)
with ZipFile(archive_path) as archive:
    with archive.open("hour.csv") as source:
        rows = list(csv.DictReader(io.TextIOWrapper(source)))

hours = np.array([int(row["hr"]) for row in rows])
values = np.array([float(row["cnt"]) for row in rows])
dates = np.array([row["dteday"] for row in rows])
days = np.unique(dates)
cutoff = days[int(0.7 * len(days))]
train = dates < cutoff
train_hours, test_hours = hours[train], hours[~train]
train_y, test_y = values[train], values[~train]

# Выбор записей выполняется один раз для всех значений M.
rng = np.random.default_rng(42)
changed = np.zeros(len(train_y), dtype=bool)
for hour in range(24):
    ids = np.flatnonzero(train_hours == hour)
    count = max(1, int(0.05 * len(ids)))
    chosen = rng.choice(ids, size=count, replace=False)
    changed[chosen] = True
delta = 100.0

def huber(r, delta):
    """H_delta(r); r может быть числом или массивом."""
    # TODO: реализуйте функцию потерь из пункта 2.
    pass

def psi(r, delta):
    """Производная H_delta(r), включая точки +/-delta."""
    # TODO: используйте результат пункта 2.
    pass

def huber_loss(c, values, delta):
    """Средняя потеря J_H(c) для массива наблюдений values."""
    # TODO: используйте huber.
    pass

def huber_gradient(c, values, delta):
    """Производная J_H'(c) по параметру c."""
    # TODO: используйте psi и результат пункта 3.
    pass

# Исследуем один час; c0 всегда вычисляется по исходным данным.
selected = train_hours == 18
clean = train_y[selected]
bad = changed[selected]
c0 = float(np.mean(clean))
n, m = len(clean), int(np.sum(bad))
bound = 2 * m * delta / n
clean_gradient = huber_gradient(c0, clean, delta)
print(f"Проверочные дни начинаются с {cutoff}")
print(f"Час: 18; наблюдений: {n}; изменено: {m}")
print(f"c0 = {c0:.6f}; оценка 2*m*delta/n = {bound:.6f}")
grid = np.linspace(np.min(clean) - delta,
                   np.max(clean) + delta, 301)
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
for M in (0, 5000, 50000):
    damaged = clean + M * bad
    g2 = float(np.mean(c0 - damaged))
    gh = huber_gradient(c0, damaged, delta)
    difference = abs(gh - clean_gradient)
    print(f"M = {M}; J2' = {g2:.6f}; JH' = {gh:.6f}")
    print(f"JH(c0) = {huber_loss(c0, damaged, delta):.6f}")
    print(f"Изменение JH': {difference:.6f}; граница: {bound:.6f}")
    assert difference <= bound + 1e-10
    axes[0].plot(grid, [np.mean(c - damaged) for c in grid],
                 label=f"M = {M}")
    axes[1].plot(
        grid, [huber_gradient(c, damaged, delta) for c in grid],
        label=f"M = {M}",
    )
for ax, title in zip(axes, ["Квадратичная потеря", "Потеря Хьюбера"]):
    ax.axhline(0, color="gray", linestyle="--")
    ax.axvline(c0, color="gray", linestyle=":")
    ax.set(xlabel="Прогноз c", ylabel="J'(c)", title=title)
    ax.grid(True)
    ax.legend()
fig.tight_layout()

# Сохраняем все 24 часа, исходные значения и маску изменений.
data_path = Path(__file__).with_name("bike_data.npz")
np.savez(
    data_path, train_hours=train_hours, test_hours=test_hours,
    train_y=train_y, test_y=test_y, changed=changed, delta=delta,
)
print(f"Данные для практики 14 сохранены: {data_path}")
plt.show()
