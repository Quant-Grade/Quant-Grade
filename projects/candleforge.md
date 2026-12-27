[Quant-Grade](../README.md) · [All projects](README.md) · Market data and on-chain research

# CandleForge

**[Open CandleForge](https://github.com/Quant-Grade/QG-CandleForge-)** · [Short example](#try-the-example)

**In the repository** · A 24-minute window on two exchanges has 48 expected records. Repair seven holes and inspect the disputed South close. The short example below isolates one gap on a single timeline.

## Download the holes, then prove they closed

CandleForge is a Python collection and research tool with a command line, local API and optional browser console. It keeps exchange observations separate. A researcher can compare prices across venues without turning the highest print on one exchange and the lowest print on another into a tradeable candle.

![10 expected → 8 stored → 2 to recover](../art/candleforge.svg)

## Backfill and sync solve different problems

A bounded backfill compares the requested UTC interval with the timestamps stored on disk. Adjacent missing minutes become requests. A routine sync normally starts after the most recent stored candle. If the missing minutes are in the middle of yesterday’s session, advancing the latest timestamp cannot repair them.

The storage layer partitions Parquet by venue, symbol and UTC day. Decimal fields preserve price precision. An identical repeat can be counted without writing another candle. A conflicting value leaves the original observation intact and creates an issue for review. SQLite tracks coverage, jobs and provider health separately.

| Component | What to check |
| --- | --- |
| **Collection** | Backfill missing spans and stop pagination if a provider repeats its cursor. |
| **Comparison** | A composite summarizes multiple venues. Its extremes may come from different markets. |
| **Wick review** | A test that needs later observations must wait for the entire review window before recording a result. |

## The second run is the interesting one

An August 2026 exercise requested ten one-minute bars. The first pass inserted ten. A fresh process repeated the same interval and downloaded zero. Even so, a completion message alone is insufficient. The post-run timestamps and remaining gap count decide whether the request is satisfied. In a multi-venue join, a minute absent everywhere needs a separate expected calendar to be noticed.

## Where the repair ends

![Nine UTC minute opens with three missing candles grouped into two repair windows.](../art/candleforge-repair.svg)

If 09:17 and 09:18 are missing but 09:19 exists, the repair range starts at 09:17 and stops just before 09:19. The integrity check uses the same convention for the requested window and each gap. That lets two repair jobs meet at a boundary without claiming the same minute. If 09:21 is also missing, it gets its own range.

## Try the example

Find an internal two-minute gap even though the last requested minute is already present. Fill it and repeat the comparison. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/candleforge.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/candleforge.py
```

**Example output**

```text
Initial holes [3, 4] | requested on repeat 0
```

<details>
<summary>Show the Python example</summary>

```python
expected = set(range(10))
stored = {0, 1, 2, 5, 6, 7, 8, 9}
missing = sorted(expected - stored)
assert missing == [3, 4] and max(stored) == 9
stored.update(missing)
assert not expected - stored
print("Initial holes", missing, "| requested on repeat", len(expected - stored))
```

</details>

---

**Related project** · [API Registry & Level 2 Order Book](order-book.md) · Two different jobs behind a market feed
