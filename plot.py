import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import bisect

# Параметр масс системы Земля-Солнце (должен совпадать с System::kEarthSunMu в C++)
MU = 3.00348e-6


def find_lagrange_points(mu: float) -> dict:
    """Находит координаты L1-L5 во вращающейся системе отсчета."""
    sun_x = -mu
    earth_x = 1.0 - mu

    def ax_on_axis(x: float) -> float:
        dx1 = x + mu
        dx2 = x - (1.0 - mu)
        return x - (1.0 - mu) * dx1 / abs(dx1) ** 3 - mu * dx2 / abs(dx2) ** 3

    eps = min(1e-5, 0.1 * (mu / 3.0) ** (1.0 / 3.0))

    x_l3 = bisect(ax_on_axis, -2.0, sun_x - eps, xtol=1e-13)
    x_l1 = bisect(ax_on_axis, sun_x + eps, earth_x - eps, xtol=1e-13)
    x_l2 = bisect(ax_on_axis, earth_x + eps, 2.0, xtol=1e-13)

    sqrt3_2 = np.sqrt(3.0) / 2.0
    return {
        "L1": (x_l1, 0.0),
        "L2": (x_l2, 0.0),
        "L3": (x_l3, 0.0),
        "L4": (0.5 - mu, sqrt3_2),
        "L5": (0.5 - mu, -sqrt3_2),
    }


def plot_trajectory(csv_file: str = "trajectory.csv", mu: float = MU) -> None:
    df = pd.read_csv(csv_file)
    points = find_lagrange_points(mu)

    sun_x = -mu
    earth_x = 1.0 - mu

    fig, (ax_full, ax_zoom) = plt.subplots(1, 2, figsize=(15, 7))

    # --- 1. Общий вид всей системы ---
    # Орбита Земли (окружность радиуса 1 вокруг центра масс)
    theta = np.linspace(0, 2 * np.pi, 400)
    ax_full.plot(np.cos(theta), np.sin(theta), "--", color="gray", alpha=0.35, label="Орбита Земли")

    # Солнце и Земля
    ax_full.scatter(sun_x, 0, color="gold", edgecolors="orange", s=220, zorder=5, label="Солнце")
    ax_full.scatter(earth_x, 0, color="dodgerblue", s=70, zorder=5, label="Земля")

    # Точки Лагранжа L1-L5
    for name, (lx, ly) in points.items():
        ax_full.scatter(lx, ly, marker="x", color="crimson", s=60, zorder=6)
        offset_y = -0.07 if name == "L5" else 0.04
        ax_full.text(lx, ly + offset_y, name, fontsize=10, fontweight="bold", color="crimson", ha="center")

    # Траектория и точки старта/финиша
    ax_full.plot(df["x"], df["y"], color="indigo", linewidth=1.5, label="Траектория")
    ax_full.scatter(df["x"].iloc[0], df["y"].iloc[0], color="limegreen", s=40, zorder=7, label="Старт")
    ax_full.scatter(df["x"].iloc[-1], df["y"].iloc[-1], color="black", s=40, zorder=7, label="Финиш")

    ax_full.set_title("Общий вид системы Земля — Солнце")
    ax_full.set_xlabel("x (а.е.)")
    ax_full.set_ylabel("y (а.е.)")
    ax_full.set_aspect("equal", adjustable="box")
    ax_full.grid(True, linestyle=":", alpha=0.6)
    ax_full.legend(loc="upper left", fontsize=9)

    # --- 2. Крупный план области движения ---
    ax_zoom.scatter(sun_x, 0, color="gold", edgecolors="orange", s=220, zorder=5, label="Солнце")
    ax_zoom.scatter(earth_x, 0, color="dodgerblue", s=80, zorder=5, label="Земля")

    for name, (lx, ly) in points.items():
        ax_zoom.scatter(lx, ly, marker="x", color="crimson", s=70, zorder=6)
        ax_zoom.annotate(
            name,
            (lx, ly),
            textcoords="offset points",
            xytext=(0, 8),
            ha="center",
            fontsize=10,
            fontweight="bold",
            color="crimson",
        )

    ax_zoom.plot(df["x"], df["y"], color="indigo", linewidth=1.8, label="Траектория")
    ax_zoom.scatter(df["x"].iloc[0], df["y"].iloc[0], color="limegreen", s=50, zorder=7, label="Старт")
    ax_zoom.scatter(df["x"].iloc[-1], df["y"].iloc[-1], color="black", s=50, zorder=7, label="Финиш")

    # Автоматический подбор границ с небольшим запасом
    x_min, x_max = df["x"].min(), df["x"].max()
    y_min, y_max = df["y"].min(), df["y"].max()
    span = max(x_max - x_min, y_max - y_min, 1e-4)
    cx, cy = 0.5 * (x_min + x_max), 0.5 * (y_min + y_max)
    margin = 0.65 * span

    ax_zoom.set_xlim(cx - margin, cx + margin)
    ax_zoom.set_ylim(cy - margin, cy + margin)
    ax_zoom.set_title("Крупный план (область траектории)")
    ax_zoom.set_xlabel("x (а.е.)")
    ax_zoom.set_ylabel("y (а.е.)")
    ax_zoom.set_aspect("equal", adjustable="box")
    ax_zoom.grid(True, linestyle=":", alpha=0.6)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    plot_trajectory()
