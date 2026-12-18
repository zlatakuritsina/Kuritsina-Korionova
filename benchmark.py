import subprocess
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MU = 3.00348e-6
R_L4 = 0.9999984982613376
ANG_L4 = 60.00014899621545

def run_sim(method, dt, out_csv, r=R_L4, angle=ANG_L4, vx=0.0, vy=0.0, time=10.0):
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

# 1. Замер сходимости по шагу dt
T_CONV = 10.0
DT_LIST = [1/4, 1/8, 1/16, 1/32, 1/64]
x_ref, y_ref = run_sim("rk4", 1/2048, "ref.csv", r=1.0, angle=60.0, vx=0.05, time=T_CONV)

euler_errors = []
rk4_errors = []

print("\n=== ТАБЛИЦА СХОДИМОСТИ ДЛЯ ОТЧЕТА (T = 10) ===")
print(f"{'Шаг dt':<12} | {'Ошибка Euler (а.е.)':<22} | {'Ошибка RK4 (а.е.)':<22}")
print("-" * 62)

for dt in DT_LIST:
    xe, ye = run_sim("euler", dt, "tmp_e.csv", r=1.0, angle=60.0, vx=0.05, time=T_CONV)
    xr, yr = run_sim("rk4", dt, "tmp_r.csv", r=1.0, angle=60.0, vx=0.05, time=T_CONV)
    err_e = max(np.hypot(xe - x_ref, ye - y_ref), 1e-8)
    err_r = max(np.hypot(xr - x_ref, yr - y_ref), 1e-8)
    euler_errors.append(err_e)
    rk4_errors.append(err_r)
    print(f"{dt:<12.6f} | {err_e:<22.6e} | {err_r:<22.6e}")

# 2. Данные для Графика 1: Эйлер раскручивается, RK4 замыкает петлю вокруг L4
run_sim("euler", 0.05, "traj_euler_l4.csv", r=R_L4 + 5e-6, angle=ANG_L4, time=220.0)
run_sim("rk4", 0.05, "traj_rk4_l4.csv", r=R_L4 + 5e-6, angle=ANG_L4, time=1400.0)

df_e = pd.read_csv("traj_euler_l4.csv")
df_r = pd.read_csv("traj_rk4_l4.csv")

# Создаём полотно только из 2 графиков (1 строка, 2 колонки)
fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# График 1: Сравнение Эйлера и RK4 вблизи L4
axes[0].plot(df_e["x"], df_e["y"], color="tomato", linewidth=1.1, label="Эйлер (раскручивается)")
axes[0].plot(df_r["x"], df_r["y"], color="limegreen", linewidth=2.2, label="RK4 (замкнутая петля)", zorder=6)
axes[0].scatter([0.5 - MU], [np.sqrt(3)/2], color="blue", marker="*", s=120, label="Точка L4", zorder=7)
axes[0].scatter(df_r["x"].iloc[:1], df_r["y"].iloc[:1], color="black", marker="x", s=50, label="Общий старт", zorder=8)
axes[0].scatter(df_e["x"].iloc[-1:], df_e["y"].iloc[-1:], color="darkred", marker="s", s=45, label="Финиш (Эйлер)", zorder=8)
axes[0].scatter(df_r["x"].iloc[-1:], df_r["y"].iloc[-1:], color="darkgreen", marker="o", s=55, label="Финиш (RK4)", zorder=9)
axes[0].set_title("1. Устойчивость в L4: Эйлер vs RK4")
axes[0].set_xlabel("X (а.е.)")
axes[0].set_ylabel("Y (а.е.)")
axes[0].set_aspect("equal")
axes[0].grid(True, linestyle="--", alpha=0.6)
axes[0].legend(loc="lower left", fontsize=8)

# График 2: Сходимость по шагу dt
axes[1].loglog(DT_LIST, euler_errors, "o-", color="tomato", linewidth=2, label="Эйлер (1-й порядок)")
axes[1].loglog(DT_LIST, rk4_errors, "s-", color="royalblue", linewidth=2, label="RK4 (4-й порядок)")
axes[1].set_title("2. Убывание ошибки с шагом dt")
axes[1].set_xlabel("Шаг времени dt")
axes[1].set_ylabel("Ошибка положения (а.е.)")
axes[1].grid(True, which="both", linestyle="--", alpha=0.6)
axes[1].legend(fontsize=9)

plt.tight_layout()
plt.savefig("report_plots.png", dpi=300)
print("\nГотово! Графики сохранены в report_plots.png")
plt.show()