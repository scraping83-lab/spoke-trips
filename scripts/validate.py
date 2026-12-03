"""Validates the trips dataset before any notebook runs: required columns, no nulls, no negative durations."""
import sys
import pandas as pd

REQUIRED = ["ride_id", "started_at", "start_station", "end_station", "duration_min", "rider_type"]

def validate(path):
    df = pd.read_csv(path)
    problems = []
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        problems.append(f"missing columns: {', '.join(missing)}")
        return problems
    nulls = df[REQUIRED].isna().sum()
    problems += [f"{col} has {n} empty values" for col, n in nulls.items() if n]
    bad_durations = pd.to_numeric(df["duration_min"], errors="coerce").isna().sum()
    if bad_durations:
        problems.append(f"{bad_durations} trips with a non-numeric duration")
        return problems
    bad_times = pd.to_datetime(df["started_at"], errors="coerce").isna().sum()
    if bad_times:
        problems.append(f"{bad_times} trips with an unparseable start time")
    negatives = (df["duration_min"] <= 0).sum()
    if negatives:
        problems.append(f"{negatives} trips with a non-positive duration")
    return problems

if __name__ == "__main__":
    found = validate(sys.argv[1] if len(sys.argv) > 1 else "data/trips.csv")
    for p in found:
        print(f"- {p}")
    print(f"{sys.argv[1] if len(sys.argv) > 1 else 'data/trips.csv'}: {'ok' if not found else str(len(found)) + ' problem(s)'}")
    sys.exit(1 if found else 0)
