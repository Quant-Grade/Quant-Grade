[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Cub Nexus

**[Open Cub Nexus](https://github.com/Quant-Grade/QG-Cub-Nexus-)** · [Short example](#try-the-example)

**In the repository** · Start with round 12. The interrupted case falls back to 11. The collision case rejects both newer rounds and resumes 10.

## How two workers share one handoff

Cub Exchange is the public name for the Cubs Meet Up workspace. It coordinates file-based handoffs between roles that can finish at the same time, restart separately or receive a message long after it was written. The interesting part is how the reader decides what it can trust.

![Two writers → One slot → Check receipt](../art/cub-exchange.svg)

## An interrupted checkpoint

The writer identifies the intended role and round before claiming a slot. A second writer that encounters an occupied name keeps its competing submission as evidence. A completed checkpoint includes both the payload and a record of the bytes deposited. If the first writer stops after creating the payload, the reader sees an incomplete checkpoint.

The recovery reader examines rounds in descending order. A missing confirmation or a disagreement about the recorded content disqualifies a candidate. The reader reports the rejected rounds alongside the highest valid result. If none qualify, the correct answer is that recovery has no usable checkpoint.

| Component | What to check |
| --- | --- |
| **Submission** | An exclusive slot resolves simultaneous writers. Preserve collision evidence. |
| **Integrity** | Check the saved body against its companion record before accepting the payload. |
| **Recovery** | Return the selected round alongside every higher round rejected and the reason. |

## Delivery and acceptance

A handoff can pass through a queue, arrive at the receiving side and get acknowledged before the assigned agent ever acts on it. Each observation answers a different question. The archived materials also describe more than one receipt format. Two records with similar filenames cannot be assumed interchangeable.

## The sentence that changes the handoff

“I observed the repair” and “I will repair it” put different obligations on the next shift. A draft checker looks for first-person commitments and separates them from descriptions of somebody else’s work. It also flags slang inside sentences carrying evidence. I want room for personality in team chat and a precise record when someone takes responsibility. A wording check can flag ambiguity. Only the recipient can confirm what they accepted.

## Try the example

Walk backward through three synthetic rounds. The newest is incomplete, the second is inconsistent and the oldest is usable. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/cub-exchange.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/cub-exchange.py
```

**Example output**

```text
Resume 7 | rejected [9, 8]
```

<details>
<summary>Show the Python example</summary>

```python
rounds = {7: ("a", "a"), 8: ("b", "changed"), 9: ("c", None)}
rejected = []
selected = None
for number in sorted(rounds, reverse=True):
    body, receipt = rounds[number]
    if body == receipt:
        selected = number
        break
    rejected.append(number)
assert selected == 7 and rejected == [9, 8]
print("Resume", selected, "| rejected", rejected)
```

</details>

---

**Related project** · [Cub Team](cub-team.md) · Who signs off on which version?
