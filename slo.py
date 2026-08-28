#!/usr/bin/env python3
from __future__ import annotations

import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Allowed downtime budget for an SLO percent.")
    p.add_argument("percent", type=float, help="e.g. 99.9")
    p.add_argument("--window", type=int, default=30, help="days")
    args = p.parse_args()
    if not 0 < args.percent < 100:
        raise SystemExit("percent must be between 0 and 100")
    window_s = args.window * 86400
    down_s = window_s * (1 - args.percent / 100)
    print(f"SLO {args.percent}% over {args.window} days")
    print(f"allowed downtime {down_s:.0f}s  = {down_s/60:.1f} min  = {down_s/3600:.2f} hours")
    print("year (365d) would allow", f"{365*86400*(1-args.percent/100)/3600:.2f} hours down")
    print("that is the error budget — not a promise you are currently hitting it.")


if __name__ == "__main__":
    main()
