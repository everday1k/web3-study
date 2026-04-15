#!/usr/bin/env python3
"""
Crypto Price Tracker
Fetches BTC and ETH prices from CoinGecko API,
saves to CSV, and generates price history charts.
"""

import csv
import os
import sys
from datetime import datetime, timezone

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend (saves to file)
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import requests

# ── Config ────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
DATA_DIR   = os.path.join(BASE_DIR, "data")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
CSV_FILE   = os.path.join(DATA_DIR, "prices.csv")
CHART_FILE = os.path.join(CHARTS_DIR, "price_history.png")

COINGECKO_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=bitcoin,ethereum&vs_currencies=usd"
)

CSV_HEADERS = ["timestamp", "bitcoin_usd", "ethereum_usd"]

# ── Helpers ───────────────────────────────────────────────────────────────────

def ensure_dirs() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(CHARTS_DIR, exist_ok=True)


def fetch_prices() -> dict:
    """Call CoinGecko and return {bitcoin: price, ethereum: price}."""
    print("Fetching prices from CoinGecko …")
    try:
        resp = requests.get(COINGECKO_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        btc = data["bitcoin"]["usd"]
        eth = data["ethereum"]["usd"]
        print(f"  BTC: ${btc:,.2f}")
        print(f"  ETH: ${eth:,.2f}")
        return {"bitcoin": btc, "ethereum": eth}
    except requests.RequestException as exc:
        print(f"[ERROR] API request failed: {exc}", file=sys.stderr)
        sys.exit(1)


def save_to_csv(prices: dict) -> None:
    """Append one row to the CSV (create with header if new)."""
    write_header = not os.path.exists(CSV_FILE)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_HEADERS)
        if write_header:
            writer.writeheader()
        writer.writerow({
            "timestamp":    timestamp,
            "bitcoin_usd":  prices["bitcoin"],
            "ethereum_usd": prices["ethereum"],
        })
    print(f"Saved → {CSV_FILE}")


def load_csv() -> tuple[list, list, list]:
    """Return (timestamps, btc_prices, eth_prices) from the CSV."""
    timestamps, btc_prices, eth_prices = [], [], []
    if not os.path.exists(CSV_FILE):
        return timestamps, btc_prices, eth_prices

    with open(CSV_FILE, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            timestamps.append(datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S"))
            btc_prices.append(float(row["bitcoin_usd"]))
            eth_prices.append(float(row["ethereum_usd"]))
    return timestamps, btc_prices, eth_prices


def plot_chart(timestamps: list, btc: list, eth: list) -> None:
    """Generate and save a dual-axis price-history chart."""
    if len(timestamps) < 1:
        print("No data to plot yet.")
        return

    fig, ax1 = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor("#0d1117")
    ax1.set_facecolor("#161b22")

    # BTC on left axis
    color_btc = "#f7931a"
    ax1.set_xlabel("Time (UTC)", color="white", fontsize=11)
    ax1.set_ylabel("BTC Price (USD)", color=color_btc, fontsize=11)
    ax1.plot(timestamps, btc, color=color_btc, linewidth=2,
             marker="o", markersize=4, label="Bitcoin (BTC)")
    ax1.tick_params(axis="y", labelcolor=color_btc)
    ax1.tick_params(axis="x", colors="white")
    ax1.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, _: f"${x:,.0f}")
    )

    # ETH on right axis
    ax2 = ax1.twinx()
    color_eth = "#627eea"
    ax2.set_ylabel("ETH Price (USD)", color=color_eth, fontsize=11)
    ax2.plot(timestamps, eth, color=color_eth, linewidth=2,
             marker="s", markersize=4, label="Ethereum (ETH)")
    ax2.tick_params(axis="y", labelcolor=color_eth)
    ax2.yaxis.set_major_formatter(
        plt.FuncFormatter(lambda x, _: f"${x:,.0f}")
    )

    # X-axis date formatting
    if len(timestamps) > 1:
        ax1.xaxis.set_major_formatter(mdates.DateFormatter("%m/%d %H:%M"))
        fig.autofmt_xdate(rotation=30)

    # Grid & title
    ax1.grid(True, linestyle="--", alpha=0.3, color="gray")
    title_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    plt.title(f"BTC / ETH Price History  [{title_ts}]",
              color="white", fontsize=13, pad=14)

    # Combined legend
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2,
               loc="upper left", facecolor="#21262d", labelcolor="white")

    for spine in ax1.spines.values():
        spine.set_edgecolor("#30363d")
    for spine in ax2.spines.values():
        spine.set_edgecolor("#30363d")

    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close()
    print(f"Chart saved → {CHART_FILE}")


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    ensure_dirs()
    prices = fetch_prices()
    save_to_csv(prices)
    timestamps, btc, eth = load_csv()
    plot_chart(timestamps, btc, eth)
    print("Done ✓")


if __name__ == "__main__":
    main()