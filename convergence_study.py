"""Evaluate timestep sensitivity of a simplified Euler rocket flight model."""
import argparse
import csv
import json
import math
from dataclasses import replace
from pathlib import Path
from simulate import Config, simulate

def study(base=Config(), timesteps=(0.1, 0.05, 0.02, 0.01, 0.005)):
    if len(timesteps) < 2 or any(not isinstance(dt, (int, float)) or not math.isfinite(dt) or dt <= 0 for dt in timesteps):
        raise ValueError("Provide at least two positive finite timesteps")
    if len(set(timesteps)) != len(timesteps):
        raise ValueError("Timesteps must be distinct")
    rows = []
    for dt in sorted(timesteps, reverse=True):
        flight = simulate(replace(base, timestep=dt))
        rows.append({"timestep_s": dt, "peak_altitude_m": max(s["altitude_m"] for s in flight),
                     "flight_time_s": flight[-1]["time_s"], "samples": len(flight)})
    reference = rows[-1]["peak_altitude_m"]
    for row in rows:
        row["difference_from_finest_m"] = round(row["peak_altitude_m"] - reference, 4)
    return {"reference_timestep_s": rows[-1]["timestep_s"], "results": rows,
            "disclaimer": "Numerical sensitivity study only; finer steps do not validate physical accuracy."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    result = study()
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=result["results"][0].keys())
            writer.writeheader()
            writer.writerows(result["results"])
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
