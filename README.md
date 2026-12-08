# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/bupznguyen/makefun-solana-research/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/bupznguyen/makefun-solana-research/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

`main.py` (stdlib only) writes a practical AI workflow formula for automating
daily Solana market research and alerting to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The formula

Daily 07:00 UTC: pull SOL price and volume (Binance, CoinGecko), on-chain tx
count and active wallets (Solscan, Helius), top-10 DEX pool flows, funding
rates (Drift), and X/Telegram sentiment (LunarCrush). Rank signals: price move
over 3% with volume 2x the 7-day average, whale moves over $1M, TVL shift
over 5%. Alert only when 2+ signals agree; route to Telegram with source
links; dedupe with a 4h cooldown per signal. Sunday: same loop, lower
thresholds, no alert unless 3 signals agree.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (492 characters) into `$MAKEFUN_OUTPUT_DIR` (default `/output`).
