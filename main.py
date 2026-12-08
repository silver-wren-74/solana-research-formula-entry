#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (1-600 UTF-8 chars).
Deterministic, no network, stdlib only.
"""

import os

FORMULA = (
    "SOLANA DAILY FORMULA, 06:00 UTC, Python/httpx. "
    "1) PRICE: CoinGecko + Binance SOL/USDT, SOL/BTC, Drift funding; 24h change. "
    "2) ON-CHAIN: Helius RPC, Jupiter/Raydium volume, new mints, top-100 wallets; "
    "flag >$250k. "
    "3) SENTIMENT: LunarCrush + X, FinBERT; act only if sentiment + volume z>2. "
    "4) MODEL: GPT-5-mini ranks top 5, thesis + invalidation each. "
    "5) ALERTS: Telegram 06:30 UTC digest; instant only whale moves, funding "
    "+/-0.05%/8h; dedupe 12h, cooldown 4h. "
    "6) SAFETY: 3 retries, cache last good data, page on-call if a feed dies, "
    "$2/day cap. "
    "Lead rule: no alert on one signal - 2 of 3 must agree."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
