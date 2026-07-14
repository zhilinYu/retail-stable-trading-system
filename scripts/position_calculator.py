#!/usr/bin/env python3
"""Position sizing helper for retail-stable-trading-system."""

from __future__ import annotations

import argparse


def positive_float(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate risk-first position sizing.")
    parser.add_argument("--account", type=positive_float, required=True, help="Total account value")
    parser.add_argument("--risk-pct", type=positive_float, required=True, help="Maximum single-trade loss as percent of account")
    parser.add_argument("--entry", type=positive_float, required=True, help="Planned entry price")
    parser.add_argument("--stop", type=positive_float, required=True, help="Stop-loss price")
    args = parser.parse_args()

    if args.stop >= args.entry:
        raise SystemExit("stop price must be lower than entry price for long trades")

    max_loss = args.account * args.risk_pct / 100
    stop_distance_pct = (args.entry - args.stop) / args.entry * 100
    position_value = max_loss / (stop_distance_pct / 100)
    shares_lot = int(position_value / args.entry / 100) * 100
    actual_value = shares_lot * args.entry
    actual_loss = shares_lot * (args.entry - args.stop)
    account_position_pct = actual_value / args.account * 100

    print(f"account={args.account:.2f}")
    print(f"risk_pct={args.risk_pct:.2f}%")
    print(f"max_loss={max_loss:.2f}")
    print(f"entry={args.entry:.3f}")
    print(f"stop={args.stop:.3f}")
    print(f"stop_distance_pct={stop_distance_pct:.2f}%")
    print(f"theoretical_position_value={position_value:.2f}")
    print(f"shares_lot_100={shares_lot}")
    print(f"actual_position_value={actual_value:.2f}")
    print(f"actual_loss_at_stop={actual_loss:.2f}")
    print(f"account_position_pct={account_position_pct:.2f}%")


if __name__ == "__main__":
    main()
