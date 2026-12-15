import argparse
import csv
import json
import os
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel
from models import Hub, SERVICE_CLASSES, make_parcel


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


def cmd_summary(args):
    """Print the 4-line summary of a bookings file."""
    hub, rejected = load_bookings(args.bookings)
    total = sum(p.charge() for p in hub)
    counts = {service: 0 for service in SERVICE_CLASSES}
    for p in hub:
        counts[p.service] += 1
    by_service = ", ".join(f"{name}={counts[name]}" for name in sorted(counts))
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {total}")
    print(f"By service: {by_service}")
    return 0


def cmd_export(args):
    """Write the bookings report to a JSON file."""
    hub, rejected = load_bookings(args.bookings)
    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": sum(p.charge() for p in hub),
        "parcels": [p.to_dict() for p in hub],
    }
    folder = os.path.dirname(args.output)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(args.output, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Wrote {args.output} ({len(hub)} parcels)")
    return 0


def load_roads(path):
    """Read a roads CSV (from,to,km) and return a graph."""
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)                      # skip the header
        rows = [(a.strip(), b.strip(), int(km)) for a, b, km in reader]
    return build_graph(rows)


def cmd_route(args):
    """Print the shortest route between two towns."""
    graph = load_roads(args.roads)
    km, path = shortest_route(graph, args.start, args.end)
    if km is None:
        print(f"No route from {args.start} to {args.end}")
    else:
        print(f"{' -> '.join(path)} ({km} km)")
    return 0


def build_parser():
    """Create the argparse parser with the 3 commands."""
    parser = argparse.ArgumentParser(prog="vps.py", description="Vaigai Parcel Service tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p_sum = sub.add_parser("summary", help="show a summary of a bookings file")
    p_sum.add_argument("bookings")
    p_sum.set_defaults(func=cmd_summary)

    p_exp = sub.add_parser("export", help="write a JSON report")
    p_exp.add_argument("bookings")
    p_exp.add_argument("output")
    p_exp.set_defaults(func=cmd_export)

    p_route = sub.add_parser("route", help="find the shortest route between two towns")
    p_route.add_argument("start")
    p_route.add_argument("end")
    p_route.add_argument("--roads", default="data/roads.csv")
    p_route.set_defaults(func=cmd_route)

    return parser


def main(argv=None):
    """Run the command line tool and return the exit code."""
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())