"""Discover JURY pools using the exact master (including workchain -1)."""
from decimal import Decimal
from assets import MASTER, fetch
from scripts.project_runtime import canonical_address

API = "https://api.dexscreener.com"
NATIVE = "EQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAM9c"

def collect(now, master=MASTER):
    token = canonical_address(master)
    rows = {}
    pairs = fetch(f"/token-pairs/v1/ton/{master}", api=API)
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("No indexed JURY pairs returned")
    for pair in pairs:
        if pair.get("chainId") != "ton":
            continue
        sides = [pair["baseToken"], pair["quoteToken"]]
        raw = [canonical_address(side["address"]) for side in sides]
        if raw.count(token) != 1:
            continue
        other = sides[1 - raw.index(token)]
        address = pair["pairAddress"]
        reserve = (pair.get("liquidity") or {}).get("usd")
        if reserve is not None and (not Decimal(str(reserve)).is_finite() or reserve < 0):
            raise ValueError("Invalid liquidity")
        dex = pair["dexId"]
        rows[canonical_address(address)] = {
            "address": address, "token": other["address"],
            "symbol": "GRAM" if canonical_address(other["address"]) == canonical_address(NATIVE) else other["symbol"],
            "dex": {"dedust": "DeDust", "stonfi": "STON.fi"}.get(dex, dex),
            "liquidityUsd": reserve,
        }
    if not rows:
        raise ValueError("No exact-contract pools indexed")
    return {"asOf": now, "source": "DEX Screener", "rows": list(rows.values())}
