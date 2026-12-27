[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Mission Kernel

**[Open Mission Kernel](https://github.com/Quant-Grade/QG-Mission-Kernel-)** · [Short example](#try-the-example)

**In the repository** · Compare **Retry** with **Changed receipt**. Repeating a decision is different from assigning a second meaning to its identifier.

## A correct refusal can be a passing result

The Mission Control Kernel tracks a task as it moves from a sealed request through dispatch, result ingestion, audit and settlement. Its test harness asks whether a scenario reached the expected decision. Its controller asks whether the proposed result should become current. Those questions often have opposite answers.

![Invalid result → Reject → Test passes](../art/mission-control.svg)

## One scenario can have several records

A scenario may exercise a group of outcomes. In a documented long run, the planned workload had 512 schedule slots and 569 result receipts. A writer recorded one schedule entry per receipt. Even a perfect set of individual decisions would fail a check expecting one schedule entry per scenario.

An interrupted run makes the distinction concrete. All 244 recorded terminal decisions matched their expectations before a reported storage error. Three of eight required restart checkpoints were present. A score of 244 out of 244 describes only the observed decisions. It does not establish completion of the planned workload or successful recovery.

| Component | What to check |
| --- | --- |
| **Request** | Bind a sealed task to a particular dispatch and persist the attempt. |
| **Audit** | Keep the observed result and the independent verdict separately recoverable. |
| **Settlement** | Compare the final decision with the scenario expectation and check the resulting state revision. |

## When a provider reply goes missing

A stored request can show that an attempt began without establishing its external effect. A complete request and response can support replay. A partial record needs reconciliation. Automatically repeating an uncertain action risks duplicating the effect the controller was supposed to govern.

## What survived the interruption

The endurance record covers roughly 19½ hours. At each of three cold restarts the controller rebuilt its state and the recorded fingerprint stayed the same. The run ended on a storage error while opening the database for logging. The final review accepted the isolated recovery behavior for the initial use case and left multi-day storage growth unresolved. That distinction is why I keep the interruption in the results.

## Try the example

Group three synthetic results under two scenario IDs. Count matched decisions separately from the planned scenarios. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/mission-control.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/mission-control.py
```

**Example output**

```text
2 scenarios | 3 decisions | 3 matched
```

<details>
<summary>Show the Python example</summary>

```python
rows = [("A", "reject", "reject"), ("A", "hold", "hold"),
        ("B", "accept", "accept")]
scheduled = {key for key, _, _ in rows}
matches = sum(want == got for _, want, got in rows)
assert len(scheduled) == 2 and matches == 3
print("2 scenarios | 3 decisions | 3 matched")
```

</details>

---

**Related project** · [RaveBear Control Center](control-center.md) · What the operator sees when evidence is missing
