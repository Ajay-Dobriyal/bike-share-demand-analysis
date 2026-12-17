# Bike-Share Demand Analysis

Analyze synthetic hourly bike demand against hour of day, weekend status, and weather. This project combines reproducible data generation with operational metrics for peak demand and capacity pressure.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script saves hourly observations, hourly demand summaries, weather summaries, and a chart to `outputs/`.

## Metrics
Rides, average rides per hour, and hours above the modeled station capacity. The data intentionally contains no real station or rider information. The results are illustrative and omit network effects, rebalancing, and actual weather observations.
