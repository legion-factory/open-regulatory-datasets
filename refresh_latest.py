#!/usr/bin/env python3
"""Get a fresh snapshot of one of the datasets in this repository via its Apify Actor.

The files in data/ are static snapshots. This script runs the matching Apify
Actor (maintained by the publisher of this repository), which reads the official
source, and saves the result as CSV or JSON.

Usage:
    export APIFY_TOKEN=...                  # your own Apify API token
    python refresh_latest.py --list
    python refresh_latest.py fda-orange-book            # default: 25 rows -> fresh_fda-orange-book.csv
    python refresh_latest.py ema-epar --limit 100 --out fresh.json

Datasets (Actor, default input, price per row on the Free plan):
    edqm-cep-certificates      viktorov_aa/edqm-cep-certificates      {"maxRecords": 25}    $0.001 per certificate
    fda-orange-book            viktorov_aa/fda-orange-book            {"maxProducts": 25}   $0.002 per product-strength row
    fda-paragraph-iv           viktorov_aa/fda-paragraph-iv-scraper   {"maxRecords": 25}    $0.002 per row
    fda-opdp-untitled-letters  viktorov_aa/fda-untitled-letters       {"maxLetters": 25}    $0.005 per letter
    ema-epar                   viktorov_aa/ema-epar                   {"maxMedicines": 25}  $0.002 per medicine

Cost: every run is charged to YOUR Apify account (pay per result), at the
per-row price above times the number of rows returned, plus $0.00005 for the
Actor start (except ema-epar, which has no start charge). So the default 25-row
run costs about $0.025 (EDQM), $0.05 (Orange Book, Paragraph IV, EMA) or
$0.125 (untitled letters). Paid Apify plans have lower per-row prices.
Needs only the Python standard library (Python 3.8+).
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items"
DEFAULT_LIMIT = 25

# dataset -> Actor slug, input key for the row limit, Free plan price per row, Actor start charge
DATASETS = {
    "edqm-cep-certificates": ("viktorov_aa/edqm-cep-certificates", "maxRecords", 0.001, 0.00005),
    "fda-orange-book": ("viktorov_aa/fda-orange-book", "maxProducts", 0.002, 0.00005),
    "fda-paragraph-iv": ("viktorov_aa/fda-paragraph-iv-scraper", "maxRecords", 0.002, 0.00005),
    "fda-opdp-untitled-letters": ("viktorov_aa/fda-untitled-letters", "maxLetters", 0.005, 0.00005),
    "ema-epar": ("viktorov_aa/ema-epar", "maxMedicines", 0.002, 0.0),
}


def fetch(actor, run_input, token, timeout=300):
    """Run the Actor synchronously and return its dataset items (list of dicts)."""
    req = urllib.request.Request(
        API.format(actor=actor.replace("/", "~")),
        data=json.dumps(run_input).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token,
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def write_rows(rows, path):
    if path.endswith(".json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)
        return
    fields = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v)
                        for k, v in row.items()})


def main(argv=None):
    p = argparse.ArgumentParser(description="Fetch a fresh snapshot of a dataset in this repo via its Apify Actor")
    p.add_argument("dataset", nargs="?", choices=sorted(DATASETS), help="which dataset to refresh")
    p.add_argument("--list", action="store_true", help="list datasets and Actors, then exit")
    p.add_argument("--limit", type=int, default=DEFAULT_LIMIT,
                   help="maximum rows to fetch (default %(default)s)")
    p.add_argument("--out", default=None,
                   help="output file, .csv or .json (default fresh_<dataset>.csv)")
    p.add_argument("--dry-run", action="store_true",
                   help="print the Actor and input, do not call Apify")
    a = p.parse_args(argv)
    if a.list:
        for name in sorted(DATASETS):
            actor, key, price, start = DATASETS[name]
            print("%-26s %s  {%s: %d}" % (name, actor, json.dumps(key), DEFAULT_LIMIT))
        return 0
    if not a.dataset:
        p.error("choose a dataset (or use --list)")
    if a.limit < 1:
        p.error("--limit must be at least 1")
    actor, key, price, start = DATASETS[a.dataset]
    run_input = {key: a.limit}
    out = a.out or "fresh_%s.csv" % a.dataset
    print("Actor: %s  input: %s" % (actor, json.dumps(run_input)))
    print("Estimated cost on your Apify account (Free plan prices): about $%.4f"
          % (a.limit * price + start))
    if a.dry_run:
        return 0
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit("Set APIFY_TOKEN to your Apify API token (Apify Console > Settings > API & Integrations).")
    try:
        rows = fetch(actor, run_input, token)
    except urllib.error.HTTPError as e:
        sys.exit("Apify API error %s: %s" % (e.code, e.read().decode("utf-8", "replace")[:500]))
    write_rows(rows, out)
    print("Saved %d rows to %s" % (len(rows), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
