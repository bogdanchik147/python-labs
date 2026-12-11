import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar
from scipy.integrate import quad


hours_obs = np.array([0, 1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23], dtype=float)

temp_obs = np.array([16.5, 16.1, 15.8, 15.5, 16.0, 18.5, 20.1, 23.5, 25.0, 26.8, 27.1, 26.0, 24.5, 21.0, 19.5, 18.0, 17.2])

print("Наблюдения (час -> температура):")
for h, t in zip(hours_obs, temp_obs):
    print(f"  {int(h):02d}:00 -> {t:.2f} °C")


spline = CubicSpline(hours_obs, temp_obs, bc_type="natural")
hours_full = np.arange(0, 24, 1, dtype=float)
temp_interp = spline(hours_full)

print("\nВосстановленная температура по часам:")
for h, t in zip(hours_full, temp_interp):
    print(f"  {int(h):02d}:00 -> {t:.2f} °C")



res_min = minimize_scalar(lambda h: spline(h), bounds=(0, 23), method="bounded")
res_max = minimize_scalar(lambda h: -spline(h), bounds=(0, 23), method="bounded")

t_min, h_min = spline(res_min.x), res_min.x
t_max, h_max = -res_max.fun, res_max.x

print(f"\nМинимум: {t_min:.2f} °C в {h_min:.2f} ч")
print(f"Максимум: {t_max:.2f} °C в {h_max:.2f} ч")


integral, err = quad(lambda h: spline(h), 0, 23)
avg_temp = integral / 23
print(f"\nСредняя температура за день: {avg_temp:.2f} °C")


TARGET = 22.0
def f(h):
    return spline(h) - TARGET

roots = []

for h0, h1 in zip(hours_full[:-1], hours_full[1:]):
    if f(h0) * f(h1) < 0:
        root = root_scalar(f, bracket=[h0, h1], method="brentq")
        roots.append(root.root)

print(f"\nПересечения отметки {TARGET} °C:")
for r in roots:
    hh = int(r)
    mm = int(round((r - hh) * 60))
    print(f"  в {r:.3f} ч (~{hh:02d}:{mm:02d})")


plt.figure(figsize=(11, 6))


plt.scatter(hours_obs, temp_obs, color="black", zorder=5, label="Исходные данные (с пропусками)")


h_dense = np.linspace(0, 23, 500)
plt.plot(h_dense, spline(h_dense), color="tab:blue", lw=2, label="Кубический сплайн")


plt.scatter([h_min], [t_min], color="blue", s=90, zorder=6, label="Минимум")
plt.scatter([h_max], [t_max], color="red", s=90, zorder=6, label="Максимум")


plt.axhline(TARGET, color="green", ls="--", lw=1.5, label=f"Норма {TARGET} °C")


for r in roots:
    plt.axvline(r, color="green", ls=":", lw=1)
    plt.scatter([r], [TARGET], color="green", zorder=6)

plt.title("Температура в теплице за сутки")
plt.xlabel("Час суток")
plt.ylabel("Температура, °C")
plt.xticks(range(0, 24, 2))
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("sensor_plot.png", dpi=150)
plt.show()

print("\nГрафик сохранен в файл sensor_plot.png")