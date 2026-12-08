"""Write the Daily Solana Research Formula entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = (
    # The entry text is exactly 492 characters, inside the 1-600 char gate.
    "Daily 07:00 UTC: pull SOL price and volume (Binance, CoinGecko), "
    "on-chain tx count and active wallets (Solscan, Helius), "
    "top-10 DEX pool flows, funding rates (Drift), and "
    "X/Telegram sentiment (LunarCrush). Rank signals: price move over 3% "
    "with volume 2x the 7-day average, whale moves over $1M, "
    "TVL shift over 5%. Alert only when 2+ signals agree; route to "
    "Telegram with source links; dedupe with a 4h cooldown per signal. "
    "Sunday: same loop, lower thresholds, no alert unless 3 signals agree."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
