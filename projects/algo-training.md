[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Algorithm Lab

**[Open Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-)** · Archived comparisons · executable sensitivity study

Leave out the strongest block of the synthetic sample. Check whether the improvement survives. This sensitivity exercise uses different observations and a different test from the archived study.

## Keep the experiments that said no

The training collection records what a model predicted, how predictions were evaluated and whether a proposed change improved the decision it was built to support. Those questions can have different answers. A result that failed its original test is often the fastest way to avoid repeating an expensive experiment.

![Baseline → Better forecast → Hold decision](../art/algo-training.svg)

## A concrete comparison

The archived comparison spans 92 UTC days in the fourth quarter of 2025. One hourly starting point gives 2,208 paired observations. The candidate improved part of the quantity forecast. Under the frozen decision rule its utility was −0.364043, compared with −0.362378 for the baseline. On that scale a higher value was preferable.

The paired difference came to −0.001665. All four stand-alone admission checks failed. The preserved conclusion was to abstain. Retaining the starting population, horizon and evaluation rule makes the result interpretable even after a model or feature set has been replaced.

| Component | What to check |
| --- | --- |
| **Measurement** | Freeze the sample and make the candidate and baseline answer the same question. |
| **Inference** | Use the paired difference. The recorded seven-day block interval included zero. |
| **Application** | Carry rejected routes and their reopening conditions forward with the successful ones. |

## How to reopen the question

A new study needs a reason the old comparison might change. Examples include an independently selected sample or new evidence available at the decision time. Give the new study its own definition and leave the old result intact. The original sequential research process was parked when the work shifted toward independent paper-agent construction.

## Try the example

Compare two scores where larger is better. The arithmetic and the eligibility decision are separate checks. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/algo-training.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/algo-training.py
```

**Example output**

```text
Paired difference -0.001665 | admit False
```

<details>
<summary>Show the Python example</summary>

```python
from decimal import Decimal as D

baseline, candidate = D("-0.362378"), D("-0.364043")
difference = candidate - baseline
checks = [False, False, False, False]
assert difference == D("-0.001665")
admit = difference > 0 and all(checks)
assert not admit
print("Paired difference", difference, "| admit", admit)
```

</details>

---

**Related project** · [Sequence Research Archive](research-archive.md) · Reconstruct the decision before computing the outcome
