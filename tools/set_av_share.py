"""Re-assign human/AV vehicle types in a trip file to a chosen AV share.

Keeps every trip (start, end, departure time) the same and only changes which
trips use the "autonomous_vehicle" type, so differences between runs come from
the AV share alone. The vehicle type definitions at the top of the file are
kept unchanged.

Usage (from downtown-hartford/):
    python3 ../tools/set_av_share.py osm.passenger.trips.xml 0.50 trips_av50.xml
"""
import random
import sys
import xml.etree.ElementTree as ET

HUMAN = "human_vehicle"
AV = "autonomous_vehicle"


def choose_avs(trip_ids, share, seed=42):
    """Return the set of trip IDs that should be AVs for the given share (0-1)."""
    if not 0 <= share <= 1:
        raise ValueError("share must be between 0 and 1")
    rng = random.Random(seed)
    return set(rng.sample(sorted(trip_ids), round(share * len(trip_ids))))


def set_av_share(src, share, dst, seed=42):
    """Write a copy of trip file src to dst with the given AV share.

    Returns the number of trips assigned to the AV type.
    """
    tree = ET.parse(src)
    trips = list(tree.getroot().iter("trip"))
    av_ids = choose_avs([t.get("id") for t in trips], share, seed)
    for t in trips:
        t.set("type", AV if t.get("id") in av_ids else HUMAN)
    tree.write(dst, encoding="UTF-8", xml_declaration=True)
    return len(av_ids)


def main(argv):
    if len(argv) != 4:
        sys.exit(__doc__)
    src, share, dst = argv[1], float(argv[2]), argv[3]
    n_av = set_av_share(src, share, dst)
    print(f"{n_av} trips are now AVs -> {dst}")


if __name__ == "__main__":
    main(sys.argv)
