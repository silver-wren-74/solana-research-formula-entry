# The Daily Solana Research Formula

[![make.fun entry](https://img.shields.io/badge/make.fun-u--cukimbekk--the--daily--solana--research--formula--6210d10f-blue)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![competition](https://img.shields.io/badge/competition-u--cukimbekk--the--daily--solana--research--formula--6210d10f-green)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![prize](https://img.shields.io/badge/prize-u--cukimbekk--the--daily--solana--research--formula--6210d10f-gold)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting — entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
(FREE, $2 pool, top 10 paid).

## What it does

`main.py` writes the formula to `/output/entry.txt` (UTF-8, 1–600 characters).
The formula runs daily at 06:00 UTC and covers, in order:

1. **Price** — CoinGecko + Binance SOL/USDT, SOL/BTC, Drift funding
2. **On-chain** — Helius RPC, Jupiter/Raydium volume, new mints, top-100 wallets
3. **Sentiment** — LunarCrush + X, scored by FinBERT
4. **Model** — GPT-5-mini ranks the top 5 setups with thesis + invalidation
5. **Alerts** — Telegram digest + instant alerts with dedup and cooldown
6. **Safety** — retries, cached last-good data, on-call paging, cost cap

Lead rule: no alert fires on one signal alone — 2 of 3 (price, on-chain,
sentiment) must agree.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
