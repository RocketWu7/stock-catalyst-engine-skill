#!/usr/bin/env python3
"""Lightweight portfolio constraint helper.

Inputs:
  --prices CSV with first column date and remaining columns tickers/prices
  --weights CSV with columns ticker,weight
  --candidate TICKER
  --candidate-weight decimal weight, e.g. 0.05

Outputs JSON with concentration, volatility, correlations and constraint flags.
This intentionally avoids external dependencies so it can run in minimal environments.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path


TRADING_DAYS = 252


def read_prices(path: Path) -> dict[str, list[float]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or len(reader.fieldnames) < 2:
            raise ValueError("prices CSV must contain date plus at least one ticker column")
        tickers = reader.fieldnames[1:]
        data = {t: [] for t in tickers}
        for row in reader:
            for t in tickers:
                value = row.get(t, "")
                if value:
                    data[t].append(float(value))
    return {k: v for k, v in data.items() if len(v) >= 3}


def read_weights(path: Path) -> dict[str, float]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        required = {"ticker", "weight"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError("weights CSV must contain ticker,weight columns")
        return {row["ticker"]: float(row["weight"]) for row in reader if row.get("ticker")}


def returns(series: list[float]) -> list[float]:
    out = []
    for a, b in zip(series, series[1:]):
        if a:
            out.append(b / a - 1.0)
    return out


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs) if xs else 0.0


def stdev(xs: list[float]) -> float:
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def corr(a: list[float], b: list[float]) -> float | None:
    n = min(len(a), len(b))
    if n < 3:
        return None
    a = a[-n:]
    b = b[-n:]
    sa = stdev(a)
    sb = stdev(b)
    if sa == 0 or sb == 0:
        return None
    ma = mean(a)
    mb = mean(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (n - 1)
    return cov / (sa * sb)


def portfolio_returns(ret: dict[str, list[float]], weights: dict[str, float]) -> list[float]:
    common = min((len(ret[t]) for t in weights if t in ret), default=0)
    if common == 0:
        return []
    out = []
    for i in range(-common, 0):
        out.append(sum(weights.get(t, 0.0) * ret[t][i] for t in weights if t in ret))
    return out


def normalize_after_candidate(weights: dict[str, float], candidate: str, candidate_weight: float) -> dict[str, float]:
    if candidate_weight < 0 or candidate_weight > 1:
        raise ValueError("candidate weight must be between 0 and 1")
    existing_scale = 1.0 - candidate_weight
    total_existing = sum(weights.values())
    if total_existing <= 0:
        base = {}
    else:
        base = {t: w / total_existing * existing_scale for t, w in weights.items()}
    base[candidate] = base.get(candidate, 0.0) + candidate_weight
    return base


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prices", required=True)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--candidate-weight", type=float, required=True)
    parser.add_argument("--max-single", type=float, default=0.15)
    parser.add_argument("--max-correlation", type=float, default=0.75)
    args = parser.parse_args()

    prices = read_prices(Path(args.prices))
    weights = read_weights(Path(args.weights))
    ret = {t: returns(v) for t, v in prices.items()}

    before = portfolio_returns(ret, weights)
    after_weights = normalize_after_candidate(weights, args.candidate, args.candidate_weight)
    after = portfolio_returns(ret, after_weights)

    candidate_ret = ret.get(args.candidate, [])
    correlations = {}
    if candidate_ret:
        for ticker, ticker_ret in ret.items():
            if ticker != args.candidate and ticker in weights:
                value = corr(candidate_ret, ticker_ret)
                if value is not None:
                    correlations[ticker] = value

    flags = []
    if args.candidate_weight > args.max_single:
        flags.append("candidate_weight_exceeds_max_single")
    high_corr = {k: v for k, v in correlations.items() if abs(v) >= args.max_correlation}
    if high_corr:
        flags.append("candidate_highly_correlated_with_existing_holdings")

    result = {
        "candidate": args.candidate,
        "candidate_weight": args.candidate_weight,
        "before_annualized_vol": stdev(before) * math.sqrt(TRADING_DAYS) if before else None,
        "after_annualized_vol": stdev(after) * math.sqrt(TRADING_DAYS) if after else None,
        "top_existing_weights": sorted(weights.items(), key=lambda x: x[1], reverse=True)[:10],
        "after_weights": dict(sorted(after_weights.items(), key=lambda x: x[1], reverse=True)),
        "candidate_correlations": dict(sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)),
        "flags": flags,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
