import argparse
import csv
import json
import os
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


def load_bookings(path):
    """Read a bookings CSV; return (hub, rejected rows with line numbers and reasons)."""
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)                      # skip the header (line 1)
        for row in reader:
            line = reader.line_num
            if not row:                         # empty line: skip, but line_num still counts it
                continue
            row = [value.strip() for value in row]

            if len(row) != 5:
                rejected.append({"line": line, "reason": f"Expected 5 values, got {len(row)}"})
                continue

            parcel_id, sender, destination, weight_text, service = row
            try:
                weight = float(weight_text)
            except ValueError:
                rejected.append({"line": line, "reason": f"Weight is not a number: '{weight_text}'"})
                continue

            try:
                parcel = make_parcel(parcel_id, sender, destination, weight, service)
                hub.add(parcel)
            except ValueError as error:
                rejected.append({"line": line, "reason": str(error)})

    return hub, rejected