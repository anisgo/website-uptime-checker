"""Website uptime checker.

Reads URLs from urls.txt, checks each one, prints a summary table
and appends the results to results.csv.

Usage:
    python uptime_checker.py
    python uptime_checker.py --file my_urls.txt --timeout 5
"""
import argparse
import csv
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests


def load_urls(path):
    """Return a list of URLs, ignoring blank lines and # comments."""
    lines = Path(path).read_text().splitlines()
    return [l.strip() for l in lines if l.strip() and not l.startswith("#")]


def check_url(url, timeout):
    """Check one URL. Returns (status, status_code, response_time_ms)."""
    start = time.perf_counter()
    try:
        response = requests.get(url, timeout=timeout)
        elapsed = round((time.perf_counter() - start) * 1000)
        status = "UP" if response.status_code < 400 else "DOWN"
        return status, response.status_code, elapsed
    except requests.RequestException:
        elapsed = round((time.perf_counter() - start) * 1000)
        return "DOWN", "ERROR", elapsed


def save_results(rows, csv_path):
    """Append results to a CSV file, writing a header if the file is new."""
    is_new = not Path(csv_path).exists()
    with open(csv_path, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["timestamp_utc", "url", "status", "status_code", "response_ms"])
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description="Check if websites are up.")
    parser.add_argument("--file", default="urls.txt", help="text file with one URL per line")
    parser.add_argument("--output", default="results.csv", help="CSV file to append results to")
    parser.add_argument("--timeout", type=float, default=10, help="seconds to wait per site")
    args = parser.parse_args()

    urls = load_urls(args.file)
    if not urls:
        print("No URLs found in", args.file)
        sys.exit(1)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    rows = []
    print(f"{'STATUS':<7}{'CODE':<7}{'MS':<8}URL")
    for url in urls:
        status, code, ms = check_url(url, args.timeout)
        print(f"{status:<7}{str(code):<7}{ms:<8}{url}")
        rows.append([now, url, status, code, ms])

    save_results(rows, args.output)
    down = sum(1 for r in rows if r[2] == "DOWN")
    print(f"\n{len(rows) - down}/{len(rows)} sites up. Saved to {args.output}")
    sys.exit(1 if down else 0)


if __name__ == "__main__":
    main()
