[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Visual Lab

**[Open Visual Lab](https://github.com/Quant-Grade/QG-Visual-Lab-)** · [Short example](#try-the-example)

**In the repository** · Compare a quiet desk with a flat desk. Only the second has a numeric mean. The scored counts in the historical display below describe sample size, independent of performance.

## How a scoreboard can mislead

The lab turns two independent paper ledgers into a saved view. A reader can compare both desks without running either simulation. The first number I look for is the number of outcomes that qualified for a score. A dashboard full of attempts can hide a sample of one.

![Ledger check → Read snapshot → Show status](../art/visual-lab.svg)

## Read the denominator first

The reader checks that the ledger belongs to the intended desk, takes a read-only snapshot and preserves the original status of each recent record. Stop, target and timeout are terminal outcomes with simulated profit or loss. Rejected proposals, missing inputs and unscored attempts should have no numeric return.

One historical display showed 60 and 59 attempts. Only three on the first desk and one on the second were scored. Dividing each result by all attempts answers a different question from averaging completed simulations. Neither desk had enough scored examples in that view to support a confident comparison.

| Component | What to check |
| --- | --- |
| **Ledger read** | Read each account under its own owner identity and capture the time of the read. |
| **Projection** | Keep lifetime results separate from the recent window of up to 20 records. |
| **Export** | Pair the static page with its exact machine-readable snapshot before comparing generations. |

## Why the timestamp is visible

The human view and the machine-readable snapshot are separate files. Each can be replaced cleanly while an interrupted refresh leaves them on different generations. Compare the snapshot identity and ledger-read time before treating a difference as a change in performance. An operator proposal on the page remains a proposal.

## Try the example

A missing ledger, an empty desk and a flat result take different paths through the display. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/visual-lab.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/visual-lab.py
```

**Example output**

```text
unavailable | unscored | net 0
```

<details>
<summary>Show the Python example</summary>

```python
def display(ledger):
    if ledger is None:
        return "unavailable"
    scored = [v for status, v in ledger if status in {"stop", "target", "timeout"}]
    return f"net {sum(scored)}" if scored else "unscored"

samples = [None, [("rejected", None)], [("target", 4), ("stop", -4)]]
states = list(map(display, samples))
assert states == ["unavailable", "unscored", "net 0"]
print(" | ".join(states))
```

</details>

---

**Related project** · [RaveBear Market Agents](market-agents.md) · A proposal is only the beginning
