[Quant-Grade](../README.md) · [All projects](README.md) · Local software, games and publishing

# NOVA Frontier

**Reading experiment** · Pause the scene at an overlap. Keep the character in the same position and reverse the drawing order. A screenshot can expose a depth error that a movement test misses.

Related work in [CubForge](https://github.com/Quant-Grade/QG-CubForge-)

## The renderer passed. The person still walked through the wall.

NOVA Frontier collects browser scenes, character studies and motion reviews. A useful review keeps the camera, subject and revision fixed long enough to isolate a single defect. If the character, scenery and draw order all change together, a better screenshot tells you very little about the repair.

![Fixed order → Sort by depth → Correct overlap](../art/nova-frontier.svg)

## One overlap, two rendering orders

In a documented scene, five character drawing routines ran after the scenery. A character standing behind a foreground wall could still appear on top of it. Moving the characters into the same depth-aware drawing stage gave the renderer a way to draw the near object last. The character art itself could stay unchanged.

A useful regression view includes the moment before the overlap, the crossing and the first unobstructed frame afterward. A still image can show the right surface on top while hiding a one-frame reversal during motion. That is why contact sheets and continuous playback answer different questions.

| Component | What to check |
| --- | --- |
| **Drawing order** | Place moving characters and relevant scenery in a shared depth comparison. |
| **Motion** | Inspect approach, crossing and departure from the same camera position. |
| **Acceptance** | Check contact, release and continuity independently. Keep each judgment tied to the reviewed revision. |

## The crane test

A separate lift study checked whether the payload stayed supported and whether it detached before the crane returned. A smooth return stroke still fails if the cargo follows the hook back. Support and release are observable events. The review can test them without making an aesthetic judgment about the scene.

## Try the example

Reverse the order of a character and a wall. The final layer at an overlapping pixel changes even though the objects do not. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/nova-frontier.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/nova-frontier.py
```

**Example output**

```text
Foreground after sorting wall
```

<details>
<summary>Show the Python example</summary>

```python
scene = [("wall", 8), ("walker", 3)]
fixed = scene[-1][0]
ordered = sorted(scene, key=lambda item: item[1])
visible = ordered[-1][0]
assert fixed == "walker" and visible == "wall"
print("Foreground after sorting", visible)
```

</details>

---

**Related project** · [Quant-Grade Ecosystem](quant-grade.md) · How a finding earns a place in the field guide
