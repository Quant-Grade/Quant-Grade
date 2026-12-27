[Quant-Grade](../README.md) · [All projects](README.md) · Local software, games and publishing

# Cub Social Crew

**Reading experiment** · Change just one input to a headline and check which sentence must be withdrawn. The editorial decision is easiest to inspect when every number has a source.

Related work in [Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)

## Three editorial roles, three different standards of evidence

Social Crew prepares short drafts from market observations, Bitcoin network data and software releases. The source determines the words a writer can defend. A price quote says nothing about a particular transfer, and a release announcement cannot prove that an upgrade is active on a network.

![First count → Second count → Revise the draft](../art/social-crew.svg)

## When the numbers move in opposite directions

In a recorded review, the first draft described a growing Bitcoin transaction backlog from one observation. A second capture showed 835 fewer pending transactions and 24,222 fewer virtual bytes. Aggregate pending fees had risen by 651,960 satoshis. An increase in the fee total and a decrease in the queue could both be true.

The market role needs a quote or a candle with a time. The network role needs comparable observations with the same units. The release role needs to separate a published software change from an observed activation. Code supplies the figures. The writer’s job is to choose a sentence that follows from those figures.

| Component | What to check |
| --- | --- |
| **Market desk** | A quote has a time and venue. A historical candle has an interval. |
| **Network desk** | Compare counts, virtual bytes and fees separately at matching observations. |
| **Release desk** | A software release candidate needs independent activation evidence before it can be described as deployed. |

## What happens to a rejected draft

The review keeps the rejected wording separate from a corrected comparison. A second opinion can itself be invalid. Keeping the source, draft and decision distinct gives the human reviewer a way to resolve the disagreement. The documented workflow ends with review. It makes no claim that a message went out.

## What happens if an editor changes the evidence?

The correction step rebuilds the expected proposal from a fixed source and compares it with the packet under review. Changing the evidence or adding a claim of permission puts the draft on hold. A human can still rewrite the copy for review. The resulting transcript remains an editorial candidate, and the drafting step has no role in publishing it.

## Try the example

Two invented observations reproduce the documented directions of change. Check each measure before drafting a headline. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/social-crew.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/social-crew.py
```

**Example output**

```text
Fewer transactions queued, higher aggregate pending fees.
```

<details>
<summary>Show the Python example</summary>

```python
first = dict(count=5000, vbytes=820000, fees=2000000)
last = dict(count=4165, vbytes=795778, fees=2651960)
change = {key: last[key] - first[key] for key in first}
assert change == dict(count=-835, vbytes=-24222, fees=651960)
print("Fewer transactions queued, higher aggregate pending fees.")
```

</details>

---

**Related project** · [NOVA Market Intelligence Ledger](forecast-ledger.md) · Review the call as it was written
