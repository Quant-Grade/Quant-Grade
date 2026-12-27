[Quant-Grade](../README.md) · [All projects](README.md) · Market data and on-chain research

# Data Collector

**[Open Data Collector](https://github.com/Quant-Grade/QG-Data-Collector)** · Collection and replay components · synthetic clock

Reverse the order of the input list. Revision identity and arrival time should recover the same eligible trades at a fixed cutoff.

The teaching example and the architecture use different quantities. Compare the times at which a correction becomes visible.

## A correction has two clocks

Exchange time determines which minute owns a trade. Arrival time determines when a researcher could first have known about it. The system stores observations before building summaries. Preserving both clocks makes it possible to reconstruct the original view alongside a corrected one.

![Closed minute → Late trade → Rebuild from rows](../art/cryptosystems.svg)

## What happens inside a closed minute

On a distinct arrival the microstructure collector saves the raw observation and marks the affected minute for recomputation together. Several closely spaced arrivals can be handled in one rebuild. The replacement uses the ordered observations still available for that minute. A count and a quality record accompany the new summary.

Take a minute with executions of two and three units. A one-unit trade arrives late. Writing a fresh one-unit aggregate loses five units. Adding one on every delivery introduces a different problem when the late message repeats. Rebuilding from distinct source observations gives six units in either delivery order.

| Component | What to check |
| --- | --- |
| **Collector** | Preserve event time, receipt time and the inputs used in a recomputation. |
| **Market semantics** | Validate tick and contract units before calculating derived values. Keep age separate from completeness. |
| **Sequence replay** | Use only material available at the decision cutoff and preserve the original sequence definition. |

## Three systems a replay depends on

Collection owns the observations. Market Intel defines price increments, time windows and quality. The Sequence Workstation uses those inputs to evaluate an ordered path. A current correction can improve the reconstructed history while remaining unavailable to the original decision. That is why a timestamp for the corrected publication belongs beside the market timestamp.

## Try the example

Reconstruct volume at two cutoffs. The last observation is a duplicate delivery of the previous trade. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/cryptosystems.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/cryptosystems.py
```

**Example output**

```text
At close 5 | after correction 6 | after repeat 6
```

<details>
<summary>Show the Python example</summary>

```python
events = [("a", 1, 2), ("b", 2, 3), ("c", 65, 1), ("c", 66, 1)]

def volume(cutoff):
    amounts = {}
    for trade, received, units in events:
        if received <= cutoff:
            if trade in amounts and amounts[trade] != units:
                raise ValueError("conflicting trade")
            amounts[trade] = units
    return sum(amounts.values())

assert [volume(t) for t in (60, 65, 66)] == [5, 6, 6]
print("At close 5 | after correction 6 | after repeat 6")
```

</details>

---

**Related project** · [CandleForge](candleforge.md) · Download the holes, then prove they closed
