import os
import pandas as pd
import matplotlib.pyplot as plt

TARIFF_INR_PER_KWH = 8.0      # Placeholder Tamil Nadu EV tariff (update to exact TNERC slab)
PACK_ENERGY_KWH = 40.0        # 400 V * 100 Ah / 1000
RANGE_PER_SESSION_KM = 150.0  # Assumed distance covered by one session


def main():
    df = pd.read_csv("loads_summary.csv")
    os.makedirs("plots", exist_ok=True)

    df["cooling_pct_of_pack"] = (df["cooling_kwh"] / PACK_ENERGY_KWH) * 100.0
    df["extra_cost_inr"] = df["cooling_kwh"] * TARIFF_INR_PER_KWH
    df["extra_inr_per_100km"] = (df["extra_cost_inr"] / RANGE_PER_SESSION_KM) * 100.0

    cols = [
        "c_rate",
        "cooling_mode",
        "cooling_kwh",
        "cooling_pct_of_pack",
        "extra_inr_per_100km",
    ]
    print(df[cols].to_string(index=False))

    pivot = df.pivot(index="c_rate", columns="cooling_mode", values="extra_inr_per_100km")
    ax = pivot.plot(kind="bar", figsize=(8, 5))
    ax.set_title("Extra Cooling Cost per 100 km by C-Rate")
    ax.set_xlabel("Charge Rate (C-rate)")
    ax.set_ylabel("Extra Cost (₹ / 100 km)")
    ax.grid(True, axis="y", alpha=0.3)
    plt.xticks(rotation=0)
    plt.tight_layout()

    out_path = os.path.join("plots", "cooling_cost_tradeoff.png")
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()