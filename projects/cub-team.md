[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Cub Team

**[Open Cub Team](https://github.com/Quant-Grade/QG-Cub-Team-)** · Coordination software · review simulation

Keep the approval intact and change the patch. Requiring another review protects the original reviewer from silently approving a later edit.

## Who signs off on which version?

Cub Team separates leadership, coordination, implementation and independent review. A worker can make the requested change. A reviewer can judge it sound. A leader still needs to know that the item awaiting acceptance is the same item that went through that chain.

![Reviewed file → Bytes changed → Approval held](../art/cub-team.svg)

## Follow a shift card

Take a small JSON record with one field to correct. The controller binds the task and its permitted workspace. The worker records the changed artifact and its content fingerprint. The auditor points back to the worker’s exact result. At decision time the leader can compare both the current artifact and the chain of references.

There are two independent failure modes. A replacement file can inherit the name of the approved one. A review can also refer to a previous worker response while the current output remains unchanged. Looking only at the filename catches neither. Comparing the artifact and the reviewed submission catches both.

| Component | What to check |
| --- | --- |
| **Worker** | Record the artifact produced for this assignment. |
| **Independent reviewer** | Bind the review to the submitted result and identify the evidence examined. |
| **Leader** | Confirm the reviewed content still matches before recording the final decision. |

## Recovery after a crash

The round store distinguishes a claimed dispatch from an observed outcome. If a process stops after claiming the action, a second dispatch could perform the same change twice. A saved response offers a different recovery path because the record can be completed without asking the reviewer to repeat the action.

## A plan can go stale before work starts

The round verifier checks the task identifier and the fingerprint of the context the worker received. The worker supplies a goal, an acceptance check and an assumption worth testing. Change the underlying brief while leaving the task identifier alone and the old plan fails the check. That gives a reviewer something concrete to inspect without claiming to know what the worker understood.

## Try the example

Change either the submitted text or the reference to the worker’s result. Only the intact chain passes. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/cub-team.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/cub-team.py
```

**Example output**

```text
One matching review. Two stale approvals held.
```

<details>
<summary>Show the Python example</summary>

```python
def accepted(text, submitted, reviewed, current):
    return text == submitted and reviewed == current

assert accepted("shift A", "shift A", 7, 7)
assert not accepted("shift B", "shift A", 7, 7)
assert not accepted("shift A", "shift A", 6, 7)
print("One matching review. Two stale approvals held.")
```

</details>

---

**Related project** · [Mission Control Kernel](mission-control.md) · A correct refusal can be a passing result
