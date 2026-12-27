[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Paper 100

**[Open Paper 100](https://github.com/Quant-Grade/QG-Paper-100)** · Historical replay and separate forward trial · synthetic clock

At minute 27 the outcome exists. Move the clock to 29 without changing prices. The extra two minutes change eligibility for every account, including the ten that skipped entry.

The numbers below describe different runs. The browser clock uses synthetic accounts, the historical replay audits accounting and the forward trial checks what arrived after it began.

## An account for each experiment

Paper 100 runs ten numerical learning policies on each of ten instruments. Each policy maintains its own learned state, paper cash and pending decisions. A skipped trade and a missing observation mean different things. A policy can learn from an eligible outcome even when it took no position.

![Decision → Delayed fill → Later update](../art/paper-100.svg)

## Four times matter

At a decision point the replay filters observations by their availability. A simulated entry is delayed until the next eligible minute. An outcome matures later. The model can update only when the final observation and its receipt are available. A clean chart downloaded after the fact can disguise how long that last step took.

A separate verifier checks decisions, timestamps, costs and account state. The historical exercise contained 412,342 decisions and 11,170 simulated fills. Ninety-nine accounts traded. Twelve finished positive after the modeled costs. All ten mechanism groups were negative in aggregate. The verifier can check accounting consistency without establishing that every feature choice was sound.

| Component | What to check |
| --- | --- |
| **Learning** | Ten independent numerical policies per instrument update from mature labels. |
| **Accounting** | Modeled entry and exit costs enter each paper account separately. |
| **Verification** | A replay summary and a separate verifier cover different parts of the experiment. A forward trial has its own record. |

## A different test going forward

A small prospective exercise carried over learned state while resetting simulated funds. It recorded 97 settled observations and three missing contexts, with zero trades. That checks parts of the recording path. It adds no evidence about realized fills. Funding and real order-book impact remain outside this simulation.

## Try the example

A synthetic outcome ends at minute 27. Its final input arrives two minutes later. Try updating the model at both times. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/paper-100.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/paper-100.py
```

**Example output**

```text
First eligible model update at minute 29
```

<details>
<summary>Show the Python example</summary>

```python
def eligible(now, outcome_end, received):
    return now >= max(outcome_end, received)

times = [26, 27, 28, 29]
states = [eligible(t, 27, 29) for t in times]
assert states == [False, False, False, True]
print("First eligible model update at minute", times[states.index(True)])
```

</details>

---

**Related project** · [RaveBear Market Agents](market-agents.md) · A proposal is only the beginning
