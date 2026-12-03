"""Compare human-driven and AV trips from one SUMO run.

Reads the per-trip results (tripinfos.xml), the trip file that assigns each
vehicle its type, and the console log written with ``sumo --log``. Prints
average trip measures for each vehicle type and counts SUMO's safety warnings
(emergency braking and emergency stops) by vehicle type.

Usage (from downtown-hartford/):
    python3 ../tools/compare_types.py tripinfos.xml osm.passenger.trips.xml run.log
"""
import re
import statistics
import sys
import xml.etree.ElementTree as ET
from collections import Counter

METRICS = ["duration", "waitingTime", "timeLoss", "routeLength"]
EVENTS = ["emergency braking", "emergency stop"]


def load_tripinfos(tripinfo_file):
    """Return a dict mapping each vType to a list of its trips' attributes."""
    groups = {}
    for trip in ET.parse(tripinfo_file).getroot().iter("tripinfo"):
        groups.setdefault(trip.get("vType"), []).append(trip.attrib)
    return groups


def summarize(groups, metrics=METRICS):
    """Return {vType: {"trips": n, metric: mean, ...}} for each vehicle type."""
    summary = {}
    for vtype, trips in groups.items():
        row = {"trips": len(trips)}
        for m in metrics:
            row[m] = statistics.mean(float(t[m]) for t in trips)
        summary[vtype] = row
    return summary


def load_vehicle_types(trips_file):
    """Return a dict mapping each vehicle ID to its type from the trip file."""
    return {t.get("id"): t.get("type")
            for t in ET.parse(trips_file).getroot().iter("trip")}


def count_warnings(log_file, vtype_of, events=EVENTS):
    """Count safety warnings in a SUMO log, split by vehicle type.

    Returns {event: Counter({vType: count})}. Vehicles missing from the trip
    file are counted as "unknown".
    """
    log = open(log_file, encoding="utf-8", errors="replace").read()
    counts = {}
    for event in events:
        ids = re.findall(rf"Vehicle '([^']+)' performs {event}", log)
        counts[event] = Counter(vtype_of.get(i, "unknown") for i in ids)
    return counts


def main(argv):
    if len(argv) != 4:
        sys.exit(__doc__)
    tripinfo_file, trips_file, log_file = argv[1:4]

    summary = summarize(load_tripinfos(tripinfo_file))
    print(f"{'type':<20}{'trips':>7}" + "".join(f"{m:>13}" for m in METRICS))
    for vtype, row in sorted(summary.items()):
        print(f"{vtype:<20}{row['trips']:>7}"
              + "".join(f"{row[m]:>13.1f}" for m in METRICS))

    warnings = count_warnings(log_file, load_vehicle_types(trips_file))
    for event, counts in warnings.items():
        print(f"{event}: {sum(counts.values())} events {dict(counts)}")


if __name__ == "__main__":
    main(sys.argv)
