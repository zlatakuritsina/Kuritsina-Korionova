import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Читаем результаты симуляции
df = pd.read_csv("trajectory.csv")

plt.figure(figsize=(8, 8))

# Рисуем траекторию тела
plt.plot(df["x"], df["y"], label="Траектория тела", color="royalblue", linewidth=1.5)

# Отмечаем старт и финиш
plt.scatter(df["x"].iloc[0], df["y"].iloc[0], color="green", s=60, zorder=5, label="Старт")
plt.scatter(df["x"].iloc[-1], df["y"].iloc[-1], color="red", s=60, marker="x", zorder=5, label="Финиш")

# Отмечаем Солнце, Землю и теоретическую точку L4 (в системе Земля-Солнце)
plt.scatter(0, 0, color="gold", edgecolor="orange", s=200, zorder=5, label="Солнце (0, 0)")
plt.scatter(1, 0, color="dodgerblue", s=100, zorder=5, label="Земля (1, 0)")
plt.scatter(0.5, np.sqrt(3)/2, color="purple", marker="+", s=120, zorder=5, label="Точка L4")

plt.title("Движение тела вблизи точки Лагранжа L4")
plt.xlabel("x (а.е.)")
plt.ylabel("y (а.е.)")
plt.axis("equal")  # Одинаковый масштаб по осям, чтобы орбиты не искажались
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()