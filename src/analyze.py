from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(79)
    hours = pd.date_range("2025-04-01", periods=24 * 90, freq="h")
    hour = hours.hour.to_numpy()
    weekend = (hours.day_of_week >= 5).astype(int)
    weather = rng.choice(["Clear", "Cloudy", "Rain"], len(hours), p=[.58, .30, .12])
    commute = 18 * np.exp(-((hour - 8) / 2.2) ** 2) + 22 * np.exp(-((hour - 17) / 2.8) ** 2)
    leisure = 10 * np.exp(-((hour - 13) / 4.0) ** 2)
    lam = 8 + commute * (1 - .35 * weekend) + leisure * (1 + .55 * weekend)
    lam *= np.where(weather == "Rain", .52, np.where(weather == "Cloudy", .84, 1.0))
    rides = rng.poisson(lam.clip(1, 100))
    df = pd.DataFrame({"timestamp": hours, "hour": hour, "weekend": weekend.astype(bool), "weather": weather, "rides": rides})
    df["over_capacity"] = df.rides > 60
    hourly = df.groupby("hour", as_index=False).agg(avg_rides=("rides", "mean"), peak_rides=("rides", "max"), hours_observed=("rides", "size"))
    weather_summary = df.groupby("weather", as_index=False).agg(hours=("rides", "size"), avg_rides=("rides", "mean"), over_capacity_rate=("over_capacity", "mean"))
    OUT.mkdir(exist_ok=True)
    hourly.to_csv(OUT / "demand_by_hour.csv", index=False)
    weather_summary.to_csv(OUT / "demand_by_weather.csv", index=False)
    df.to_csv(OUT / "synthetic_hourly_demand.csv", index=False)
    ax = hourly.plot(x="hour", y="avg_rides", marker="o", legend=False, title="Average hourly bike demand (synthetic)", color="#59a14f")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Average rides")
    ax.set_xticks(range(0, 24, 2))
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "hourly_demand.png", dpi=150)
    plt.close(ax.figure)
    print(weather_summary.to_string(index=False))


if __name__ == "__main__":
    main()
