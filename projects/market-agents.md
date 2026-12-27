[Quant-Grade](../README.md) · [All projects](README.md) · Quantitative experiments

# Market Agents

**[Open Market Agents](https://github.com/Quant-Grade/QG-Market-Agents-)** · Research bridge and recorded paper trial · synthetic cost model

Hold the price path fixed and raise only the costs. Check which term changes sign. Then remove a required observation and look for a score that should never have been assigned.

## A proposal is only the beginning

The research bridge separates observations, a specialist’s interpretation and the simulated result. The structure specialist examines price references. Another considers flow and positioning. A separate on-chain role investigates transfers. The availability of a role alone says nothing about the coverage of its feed.

![Proposal → Future minutes → Net after fees](../art/market-agents.svg)

## What the simulator has to know

A proposal is attached to a committed evidence snapshot. Before advancing a paper account, the simulator checks the cutoff, the required sources and whether the proposed geometry makes sense. Confirmed subsequent observations determine what happened. A missing observation can leave a gap that prevents scoring. A later explanation cannot fill that gap.

One recorded paper experiment survived a restart and reached its time limit after five bars. Its gross gain was 1.280436 simulated units. The recorded fees were 1.516711 units. The resulting loss of 0.236275 is a useful example of why a correct directional read and positive net economics are separate questions.

| Component | What to check |
| --- | --- |
| **Specialist** | Commit an interpretation against one timestamped input set. |
| **Simulator** | Validate the proposal and advance only on eligible subsequent observations. |
| **Account** | Record cost, outcome and the reason a proposal did or did not produce a scored event. |

## What a silent desk means

The later specialist experiments keep forward decisions and comparison runs separate. A series of decisions to stay out can establish that the proposal path ran. With no simulated fills, there is still no sample of execution outcomes. The Visual Lab preserves that distinction when it displays a desk.

## Try the example

Reconcile the recorded example in decimal units. A rejected proposal remains unscored. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/market-agents.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/market-agents.py
```

**Example output**

```text
Simulated net -0.236275
```

<details>
<summary>Show the Python example</summary>

```python
from decimal import Decimal as D

def settle(eligible, gross, cost):
    return D(gross) - D(cost) if eligible else None

net = settle(True, "1.280436", "1.516711")
assert net == D("-0.236275")
assert settle(False, "0", "0") is None
print("Simulated net", net)
```

</details>

---

**Related project** · [Paper 100](paper-100.md) · An account for each experiment
