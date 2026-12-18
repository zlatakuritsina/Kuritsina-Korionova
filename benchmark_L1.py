import subprocess
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MU = 3.00348e-6
# Точные полярные координаты неустойчивой точки L1 (лежит между Солнцем и Землей, угол = 0)
R_L1 = 0.989985982376
ANG_L1 = 0.0

def run_sim(method, dt, out_csv, r=R_L1, angle=ANG_L1, vx=0.0, vy=0.0, time=3.0):
    cmd = [
        ".\\build\\lagrange_sim.exe",
        "--method", method,
        "--dt", str(dt),
        "--time", str(time + 1e-6),
        "-r", str(r),
        "-a", str(angle),
        "--vx", str(vx),
        "--vy", str(vy),
        "-o", out_csv
    ]
    subprocess.run(cmd, capture_output=True, check=True)
    df = pd.read_csv(out_csv)
    return df["x"].iloc[-1], df["y"].iloc[-1]

# 1. Замер сходимости по шагу dt в окрестности неустойчивой точки L1 (T = 3.0)
T_CONV = 3.0
DT_LIST = [1/8, 1/16, 1/32, 1/64, 1/128]
x_ref, y_ref = run_sim("rk4", 1/2048, "ref_l1.csv", r=R_L1 + 1e-4, angle=ANG_L1, time=T_CONV)

euler_errors = []
rk4_errors = []

print("\n=== ТАБЛИЦА СХОДИМОСТИ В ТОЧКЕ L1 (T = 3.0) ===")
print(f"{'Шаг dt':<12} | {'Ошибка Euler (а.е.)':<22} | {'Ошибка RK4 (а.е.)':<22}")
print("-" * 62)

for dt in DT_LIST:
    xe, ye = run_sim("euler", dt, "tmp_e_l1.csv", r=R_L1 + 1e-4, angle=ANG_L1, time=T_CONV)
    xr, yr = run_sim("rk4", dt, "tmp_r_l1.csv", r=R_L1 + 1e-4, angle=ANG_L1, time=T_CONV)
    err_e = max(np.hypot(xe - x_ref, ye - y_ref), 1e-8)
    err_r = max(np.hypot(xr - x_ref, yr - y_ref), 1e-8)
    euler_errors.append(err_e)
    rk4_errors.append(err_r)
    print(f"{dt:<12.6f} | {err_e:<22.6e} | {err_r:<22.6e}")

# 2. Данные для Графика 1: Уход тела из неустойчивой точки L1 (dr = 1e-5, T = 9.2)
run_sim("euler", 0.05, "traj_euler_l1.csv", r=R_L1 + 1e-5, angle=ANG_L1, time=9.2)
run_sim("rk4", 0.05, "traj_rk4_l1.csv", r=R_L1 + 1e-5, angle=ANG_L1, time=9.2)

df_e = pd.read_csv("traj_euler_l1.csv")
df_r = pd.read_csv("traj_rk4_l1.csv")

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# График 1: Сравнение ухода от неустойчивой точки L1 (обе линии хорошо видны)
axes[0].plot(df_e["x"], df_e["y"], color="tomato", linewidth=2.6, label="Эйлер (срыв с L1)")
axes[0].plot(df_r["x"], df_r["y"], color="limegreen", linewidth=1.5, alpha=0.9, label="RK4 (точная траектория ухода)", zorder=6)
axes[0].scatter([R_L1], [0.0], color="blue", marker="*", s=140, label="Неустойчивая точка L1", zorder=7)
axes[0].scatter([1 - MU], [0.0], color="dodgerblue", s=90, label="Земля", zorder=7)
axes[0].scatter(df_r["x"].iloc[:1], df_r["y"].iloc[:1], color="black", marker="x", s=50, label="Общий старт", zorder=8)
axes[0].scatter(df_e["x"].iloc[-1:], df_e["y"].iloc[-1:], color="darkred", marker="s", s=45, label="Финиш (Эйлер)", zorder=8)
axes[0].scatter(df_r["x"].iloc[-1:], df_r["y"].iloc[-1:], color="darkgreen", marker="o", s=55, label="Финиш (RK4)", zorder=9)

axes[0].set_title("1. Неустойчивость в L1: Эйлер vs RK4 (dr = 1e-5)")
axes[0].set_xlabel("X (а.е.)")
axes[0].set_ylabel("Y (а.е.)")
axes[0].set_xlim(0.80, 1.05)
axes[0].grid(True, linestyle="--", alpha=0.6)
axes[0].legend(loc="best", fontsize=8)

# График 2: Сходимость по шагу dt вблизи L1
axes[1].loglog(DT_LIST, euler_errors, "o-", color="tomato", linewidth=2, label="Эйлер (1-й порядок)")
axes[1].loglog(DT_LIST, rk4_errors, "s-", color="royalblue", linewidth=2, label="RK4 (4-й порядок)")
axes[1].set_title("2. Убывание ошибки с шагом dt вблизи L1")
axes[1].set_xlabel("Шаг времени dt")
axes[1].set_ylabel("Ошибка положения (а.е.)")
axes[1].grid(True, which="both", linestyle="--", alpha=0.6)
axes[1].legend(fontsize=9)

plt.tight_layout()
plt.savefig("report_plots_L1.png", dpi=300)
print("\nГотово! Графики для L1 сохранены в report_plots_L1.png")
plt.show()