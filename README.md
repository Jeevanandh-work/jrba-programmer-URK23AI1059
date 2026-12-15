# Vaigai Parcel Service (VPS) Tool

Student: Jeevanandh M | Register number: URK23AI1059

A Python command-line tool that checks daily parcel bookings, calculates charges, finds the shortest van route between towns and produces billing totals. It uses only the Python standard library and pytest.

## How to run

```
python -m venv .venv
.venv\Scripts\activate          (Windows)   |   source .venv/bin/activate   (Mac/Linux)
pip install -r requirements.txt
python vps.py summary data/bookings.csv
python -m pytest
```

Run every command from the repository's top folder.

## Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary <bookings.csv>` | Prints 4 lines: valid bookings, rejected rows, total charge, and count by service | 0 = success; 1 = file not found |
| `python vps.py export <bookings.csv> <output.json>` | Writes a JSON report (valid_count, rejected, total_charge, parcels) and creates the output folder if needed | 0 = success; 1 = file not found |
| `python vps.py route <from> <to> [--roads <file>]` | Prints the shortest route and km (uses `data/roads.csv` unless `--roads` is given). Prints `No route from <from> to <to>` if none | 0 = success, including "no route"; 1 = unknown town or file not found |

## Files

| File | Purpose |
|---|---|
| `algorithms.py` | Search, sort and route functions |
| `COMPLEXITY.md` | Big-O of each function |
| `bench.py` | Timing experiment |
| `models.py` | Parcel classes and Hub |
| `vps.py` | Command-line tool |
| `billing.py` | Monthly billing module |
| `tests/test_vps.py` | Automated tests |
| `BUGS.md` | Billing bugs found and fixed |