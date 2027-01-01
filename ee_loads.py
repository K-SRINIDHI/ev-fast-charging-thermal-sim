import csv

# Pack & charging assumptions
pack_voltage_v = 400.0      # Nominal pack voltage (V)
pack_capacity_ah = 100.0    # Capacity (Ah) -> 40 kWh nominal
internal_res_ohm = 0.05     # Equivalent internal resistance (Ohm)
charge_duration_hr = 0.5    # Example session duration (hours)

c_rates = [1.0, 2.0, 3.0]

cooling_options = {
    "passive": 0.0,
    "air_fan": 350.0,
    "liquid_chiller": 1500.0,
}

rows = []
for c_rate in c_rates:
    current_a = c_rate * pack_capacity_ah
    q_gen_w = (current_a ** 2) * internal_res_ohm

    for cooling_mode, q_cool_w in cooling_options.items():
        net_heat_w = q_gen_w - q_cool_w
        cooling_kwh = (q_cool_w * charge_duration_hr) / 1000.0

        rows.append({
            "c_rate": c_rate,
            "current_a": round(current_a, 2),
            "q_gen_w": round(q_gen_w, 2),
            "cooling_mode": cooling_mode,
            "q_cool_w": round(q_cool_w, 2),
            "net_heat_w": round(net_heat_w, 2),
            "charge_duration_hr": charge_duration_hr,
            "cooling_kwh": round(cooling_kwh, 4),
        })

output_file = "loads_summary.csv"
fieldnames = list(rows[0].keys())

with open(output_file, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows to {output_file}")