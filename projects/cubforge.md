[Quant-Grade](../README.md) · [All projects](README.md) · Local software, games and publishing

# CubForge

**[Open CubForge](https://github.com/Quant-Grade/QG-CubForge-)** · Two game editions · single-player puzzle and action replay

Lose the reply on a move in Lantern Run. Retry it and watch the counter. Then switch to the two-player replay and compare a retry by the original actor with a competing pickup.

The offline puzzle resets on refresh. The shared-world design below explains why the original server needs a more durable answer.

## A shared world has to remember what happened

CubForge uses a browser as the human player’s window into a persistent world. Software players interact through structured actions. That creates a game design problem with a systems consequence. A slow response should leave the player uncertain about the reply, never accidentally perform a second move.

![Open door → Reply lost → Still open](../art/cubforge.svg)

## Two editions, two kinds of interaction

Living World connects Briarfall and Emberdeep through region interactions. A click on stairs is interpreted as travel. The world applies the region change, updates state and gives the next view a location to draw. The chronicle gives a player a way to revisit events that are no longer visible on screen.

Target Lock explores tactical encounters, party progression and village quests. It uses a different action format and stores encounter outcomes. When a reply goes missing, the client needs the identity of the original player, world and action. Changing any of those can turn an apparent retry into a different move.

| Component | What to check |
| --- | --- |
| **Living World** | Region, adventure and world rules turn a local interaction into a persistent change. |
| **Target Lock** | An encounter binds the world, actor and request to an outcome the client can retrieve. |
| **Chronicle** | Keep historical events readable separately from the current view of the map. |

## A companion changes the design

A separate escort study asks the player to bring a companion to a gate. Position, pursuit, healing and terminal outcomes matter together. A movement test that checks only the player’s final coordinates can pass even when the companion never arrived. That study was a separate candidate. The public replay isolates the action and its receipt.

## Three players arrive at Briarfall

![A player between two eligible trees with identical charges, level and distance.](../art/cubforge-choice.svg)

Suppose a player asks to gather wood without naming a tree. The adventure engine narrows the search to nearby resources for that skill. It prioritizes available charges, then orders candidates by level, distance and identifier. That last tie-break matters when two identical trees are within reach. The same world and the same action should pick the same tree. For two otherwise equal candidates named A and B, the ordering selects A.

## Try the example

A player repeats an open request after losing the reply. The second call returns the stored outcome and leaves the world revision alone. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/cubforge.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/cubforge.py
```

**Example output**

```text
{'door': 'open', 'revision': 1}
```

<details>
<summary>Show the Python example</summary>

```python
receipts = {}
world = {"door": "closed", "revision": 0}

def open_door(player, request):
    key = ("village", player, request, "open")
    if key not in receipts:
        world["door"] = "open"
        world["revision"] += 1
        receipts[key] = world.copy()
    return receipts[key].copy()

first = open_door("visitor", 7)
assert open_door("visitor", 7) == first
assert world["revision"] == 1
print(world)
```

</details>

---

**Related project** · [Cub Exchange · Cubs Meet Up](cub-exchange.md) · How two workers share one handoff
