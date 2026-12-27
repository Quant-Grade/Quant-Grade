[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Sequence Research Archive

**Reading experiment** · Cover the future observations, write down which event must come first and then uncover the record one interval at a time. Keep unresolved cases in the count.

Related work in [NOVA Market Ledger](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-)

## Reconstruct the decision before computing the outcome

The Sequence Research Archive organizes studies around the event that started the measurement. A reviewer needs the original reference, when the event became eligible, which later observations counted and how the study treated an interruption. A result table alone rarely preserves all four.

![Define setup → Check timing → Replay in order](../art/research-archive.svg)

## The difference between reaching and reaching first

One archived structural expansion study uses a thirty-minute observation window of confirmed, contiguous bars. It measures how far price moved in each direction and separately asks which of two boundaries appeared first. A later favorable excursion can coexist with an earlier adverse crossing. Counting only the largest excursion silently answers an easier question.

The study retains ambiguous ordering when both boundaries fall inside the same minute. Gaps pose a second problem. If observations jump from minute two to minute four, ordering after the gap cannot establish what happened in minute three. A replay should expose that uncertainty even when the remaining bars look clean.

| Component | What to check |
| --- | --- |
| **Source study** | Recover the original cohort, reference and eligible decision time. |
| **Sequence** | Require contiguous observations. Record the earliest qualifying touch and preserve ties. |
| **Comparison** | Keep excursion statistics separate from first-touch results and state the exclusions for each. |

## How I would compare two studies

Match their reference definitions, starting clocks, horizon and missing-data rules before comparing their rates. A later study that repairs a hindsight issue should point back to the earlier record and preserve the reason for the change. That makes the correction useful for future experiments.

## Try the example

Inspect three small windows. An earlier crossing, a same-minute tie and missing evidence lead to different classifications. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/research-archive.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/research-archive.py
```

**Example output**

```text
Earlier crossing, unresolved tie and missing minute checked.
```

<details>
<summary>Show the Python example</summary>

```python
def first(rows):
    for expected, (minute, low, high) in enumerate(rows, start=1):
        if minute != expected:
            return "gap"
        if low <= 95 and high >= 105:
            return "tie"
        if low <= 95 or high >= 105:
            return "lower" if low <= 95 else "upper"
    return "neither"

assert first([(1, 94, 102), (2, 99, 107)]) == "lower"
assert first([(1, 94, 107)]) == "tie"
assert first([(2, 99, 107)]) == "gap"
print("Earlier crossing, unresolved tie and missing minute checked.")
```

</details>

---

**Related project** · [Mathematical Auction Atlas](auction-atlas.md) · An interval tells you less than a path
