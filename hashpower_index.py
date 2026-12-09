#!/usr/bin/env python3
"""Print the RentHash Hashpower Price Index from its public JSON feed.

The index is the median price to rent one unit of hashrate for 24 hours,
per mining algorithm, calculated from live in-stock packages.

Data: https://renthash.io/hashpower-price-index (free to use with a link).
No dependencies beyond the Python 3.8+ standard library.
"""
import argparse
import json
import sys
import urllib.request

FEED_URL = "https://renthash.io/hashpower-price-index.json"


def fetch(url=FEED_URL, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "hashpower-index-cli/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def money(value):
    if value >= 100:
        return f"${value:,.0f}"
    if value >= 1:
        return f"${value:,.2f}"
    return f"${value:.4f}"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Hashpower Price Index (RentHash)")
    parser.add_argument("--algo", help="only this algorithm, e.g. sha256, scrypt, randomx")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    parser.add_argument("--url", default=FEED_URL, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    try:
        data = fetch(args.url)
    except Exception as exc:  # network errors, bad JSON
        print(f"Could not load the index: {exc}", file=sys.stderr)
        return 1

    rows = data.get("algorithms", [])
    if args.algo:
        rows = [r for r in rows if r.get("algo") == args.algo.lower()]
        if not rows:
            known = ", ".join(r["algo"] for r in data.get("algorithms", []))
            print(f"Unknown algorithm '{args.algo}'. Available: {known}", file=sys.stderr)
            return 2

    if args.json:
        print(json.dumps(rows if args.algo else data, indent=2))
        return 0

    print(f"Hashpower Price Index - {data.get('date')} (updated {data.get('generated_at')})")
    print("Median price to rent 1 unit for 24 hours\n")
    print(f"{'Algorithm':<12}{'Unit':<7}{'Median':>11}{'Low':>11}{'High':>11}{'Packages':>10}")
    for r in rows:
        print(f"{r['name']:<12}{r['unit']:<7}{money(r['median_usd_per_unit_day']):>11}"
              f"{money(r['low_usd_per_unit_day']):>11}{money(r['high_usd_per_unit_day']):>11}"
              f"{r['packages_sampled']:>10}")
    print(f"\nSource: {data.get('url')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
