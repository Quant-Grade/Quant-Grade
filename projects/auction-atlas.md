[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Mathematical Auction Atlas

**Reading experiment** · Draw two routes between the same open and close. Visit the high first on one route and the low first on the other. The candle survives the change. The order of events does not.

Related work in [Paper 100](https://github.com/Quant-Grade/QG-Paper-100)

## An interval tells you less than a path

The Mathematical Auction Atlas examines what can be deduced from incomplete observations. The simplest example is a candle whose high and low both cross boundaries you care about. The chart tells you the range. An order-sensitive study needs to know which boundary was reached first.

![Same open → Different order → Same close](../art/auction-atlas.svg)

## Construct a counterexample

Take an open of 100, a high of 105, a low of 95 and a close of 101. A path can visit 105 first and then 95. Another can make the opposite trip and still close at 101. The two paths have identical candle summaries and contradictory answers to the first-touch question. One counterexample is enough to show that the summary cannot settle the question.

That distinction extends to work on price distributions, volume-weighted averages and constrained paths. A bound can rule out a proposed event under specific assumptions. A feasible example demonstrates that an event could happen. Frequency and predictive value require observations and a separate statistical comparison.

| Component | What to check |
| --- | --- |
| **Inputs** | Fix the open, high, low, close and boundaries before constructing paths. |
| **Mathematics** | Test which paths remain feasible under the stated constraints. |
| **Research** | Count unresolved observations explicitly. Use higher resolution only if the extra evidence exists. |

## Why keep an unresolved category?

Dropping every ambiguous case changes the population. Assigning the favorable ordering to every tie changes the outcome. A useful report shows the number of ambiguous cases and the range of answers under different resolutions. Finer data can narrow that range if it was actually available.

## Try the example

Construct two contradictory paths and verify that their OHLC summaries are identical. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/auction-atlas.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/auction-atlas.py
```

**Example output**

```text
(100, 105, 95, 101) cannot determine the first boundary
```

<details>
<summary>Show the Python example</summary>

```python
def candle(path):
    return path[0], max(path), min(path), path[-1]

a = [100, 105, 95, 101]
b = [100, 95, 105, 101]
assert candle(a) == candle(b)
assert (a.index(105) < a.index(95)) != (b.index(105) < b.index(95))
print(candle(a), "cannot determine the first boundary")
```

</details>

---

**Related project** · [Sequence Research Archive](research-archive.md) · Reconstruct the decision before computing the outcome
