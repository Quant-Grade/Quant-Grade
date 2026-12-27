[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# NOVA Market Ledger

**[Open NOVA Market Ledger](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-)** · [Short example](#try-the-example)

**In the repository** · The full replay stops at **Target too early** if the target appears before confirmation. It reserves **Partial** for a started sequence that remains unfinished at expiry. The short example below uses “partial” for any target before confirmation.

## Review the call as it was written

The ledger pairs an original conditional statement with a later observation. It retains the recording time, the latest eligible input, the trigger, the invalidation rule and the deadline. That makes a deceptively simple question answerable. Was the call already on record when the event occurred?

![Short example only. A target before confirmation returns partial.](../art/forecast-ledger.svg)

## An example where order changes the answer

Suppose the condition requires a fresh crossing, a held retest and three subsequent closes. The target must still be untouched when that sequence completes. If the target comes first, the later retest cannot retroactively earn credit. If the first attempt failed and the original rule allows one attempt, a cleaner second approach belongs to a different hypothesis.

The review distinguishes an observed match, a contradiction, a partial path and a condition that never triggered. A horizon still in progress stays pending. Missing inputs or a statement too vague to evaluate belong in an unscorable category. Combining all those cases into one percentage would hide which question the percentage answers.

| Component | What to check |
| --- | --- |
| **Original entry** | Pin the conditional statement, the available observations and the deadline. |
| **Later evidence** | Use confirmed observations and preserve time order. An overlapping candle can leave order unknown. |
| **Disposition** | Append the result to the original identifier and carry only genuinely open horizons forward. |

## Clock discipline

The records group checkpoints by Eastern calendar date and preserve observation times in UTC. A daily reset and a session anchor can give different reference prices. A later reader needs the original definition. An incomplete tape sample cannot establish cumulative flow over a wider window.

## Try the example

Compare two complete event lists with the same events in different orders. The toy rule checks only ordering. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/forecast-ledger.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/forecast-ledger.py
```

**Example output**

```text
match partial
```

<details>
<summary>Show the Python example</summary>

```python
def review(events):
    trigger = events.index("confirmed")
    target = events.index("target")
    return "match" if trigger < target else "partial"

a = ["cross", "retest", "confirmed", "target"]
b = ["cross", "target", "retest", "confirmed"]
assert [review(a), review(b)] == ["match", "partial"]
print(review(a), review(b))
```

</details>

---

**Related project** · [Sequence Research Archive](research-archive.md) · Reconstruct the decision before computing the outcome
