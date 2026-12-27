[Quant-Grade](../README.md) · [All projects](README.md) · Market data and on-chain research

# API Registry & Level 2 Order Book

**Reading experiment** · Start with a healthy heartbeat and a missing book update. Which parts of the price display can still be trusted?

Related work in [BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)

## Two different jobs behind a market feed

The registry describes what a provider says a channel supplies. The offline book tests whether a particular reconstruction behaves as expected. Keeping those jobs separate lets a researcher compare contracts before a network adapter or account is involved.

![Test snapshot → Check top 10 → Bid and offer](../art/order-book.svg)

## The first five channels

The pilot covers Kraken spot book, trades, instrument definitions, status and heartbeat. Book updates change price levels. Trades describe executions. Instrument metadata supplies units and precision. Status and heartbeat provide context for interpreting silence. A heartbeat by itself cannot certify an order book.

At reconstruction time a fresh snapshot creates the baseline. Ordered changes update the two sides, including removal of levels whose quantity goes to zero. The validation step checks the top ten levels on either side. A deeper discrepancy can survive that check. An invalid frame clears the usable book until a new snapshot establishes state again.

| Component | What to check |
| --- | --- |
| **Contract lookup** | Check channel purpose, units and whether a snapshot is required. |
| **Book mutation** | Updates replace absolute size. Multiple writes at one price are processed in message order. |
| **Acceptance** | Reject empty or crossed books. Preserve decimal formatting for the venue checksum. |

## One inspectable result

The stored fixture reports a best bid of 45,283.5 and an offer of 45,285.2. Their midpoint is 45,284.35. The spread is 1.7 price units, roughly 0.3754 basis points. The fixture carries no live event time. It illustrates book arithmetic without claiming transport health, freshness or live market coverage.

## Try the example

Remove the best offer in a tiny book. Observe that the spread widens even though the bid did not move. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/order-book.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/order-book.py
```

**Example output**

```text
Spread widened from 1.7 to 3.5
```

<details>
<summary>Show the Python example</summary>

```python
from decimal import Decimal as D

bids = {D("45283.5"): 2}
asks = {D("45285.2"): 3, D("45287.0"): 1}

def spread():
    return min(asks) - max(bids)

assert spread() == D("1.7")
del asks[D("45285.2")]
assert spread() == D("3.5")
print("Spread widened from 1.7 to 3.5")
```

</details>

---

**Related project** · [CryptoSystems](cryptosystems.md) · A correction has two clocks
