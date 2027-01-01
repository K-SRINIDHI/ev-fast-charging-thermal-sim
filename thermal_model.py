import os
import pandas as pd
import matplotlib.pyplot as plt

C_TH = 45000.0       # Pack heat capacity (J/°C)
H_EFF = 25.0         # Natural heat loss coefficient (W/°C)
DT = 10.0            # Time step (seconds)
DURATION_S = 1800.0  # 30 minutes
AMBIENT_TEMPS = [25.0, 35.0, 45.0]


def simulate_temp(t_amb, q_gen_w, q_cool_w, duration_s=DURATION_S, dt=DT):
    steps = int(duration_s / dt)
    times_min = []
    temps_c = []
    temp = t_amb

    for i in range(steps + 1):
        times_min.append((i * dt) / 60.0)
        temps_c.append(temp)
        q_loss_w = H_EFF * (temp - t_amb)
        d_temp = ((q_gen_w - q_cool_w - q_loss_w) / C_TH) * dt
        temp += d_temp

    return times_min, temps_c


def main():
    df = pd.read_csv("loads_summary.csv")
    os.makedirs("plots", exist_ok=True)

    for t_amb in AMBIENT_TEMPS:
        plt.figure(figsize=(8, 5))
        for _, row in df.iterrows():
            times_min, temps_c = simulate_temp(
                t_amb=t_amb,
                q_gen_w=float(row["q_gen_w"]),
                q_cool_w=float(row["q_cool_w"]),
            )
            label = f"{row['c_rate']}C - {row['cooling_mode']}"
            plt.plot(times_min, temps_c, label=label)

        plt.title(f"Pack Temperature vs. Time (Ambient {t_amb:.0f}°C)")
        plt.xlabel("Time (minutes)")
        plt.ylabel("Temperature (°C)")
        plt.legend(fontsize=8, ncol=2)
        plt.grid(True, alpha=0.3)
        plt.ylim(0, 170)
        plt.axhline(60, color="red", linestyle="--", linewidth=1, label="60°C safety limit")
        plt.tight_layout()

        out_path = os.path.join("plots", f"temp_{int(t_amb)}C.png")
        plt.savefig(out_path, dpi=150)
        plt.close()
        print(f"Saved {out_path}")


if __name__ == "__main__":
    main()

