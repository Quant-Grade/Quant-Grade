[Quant-Grade](../README.md) · [All projects](README.md) · Market data and on-chain research

# Whale Intelligence

**[Open Whale Intelligence](https://github.com/Quant-Grade/QG-Whale-Intelligence)** · [Short example](#try-the-example)

**In the repository** · Keep the three heights in place and replace the middle block. Check the identity and parent links. The guide example below compares block identities at two heights only.

## One transaction, several accounts of it

Whale Intelligence brings vendor reports and Ethereum chain observations into a review workflow. A transfer can appear in fragments, get corrected or lose its place on the canonical chain. A reader needs the current view and enough history to understand how it changed.

![One leg → Second leg → One transfer](../art/whale-intelligence.svg)

## Two ledgers answer different questions

For the vendor stream, the system groups transfer legs by blockchain, transaction and asset. Identical content leaves the current revision alone. A new leg can produce a revised movement without creating a second transfer. The queue update and replay position belong in the same transaction so an interruption cannot skip a report.

An Ethereum log also belongs to a particular block. When a competing block replaces it at the same height, the height alone still looks occupied. A historical regression showed an empty gap list even though the replacement block’s observations were missing. A coverage check must compare the expected block identity and its logs with the retained evidence.

| Component | What to check |
| --- | --- |
| **Transfer stream** | One movement can acquire additional wallet legs. Preserve prior revisions. |
| **Chain stream** | A block fingerprint and log position identify an observation. Track provisional, retracted and finalized states. |
| **Human review** | Attach a note to the version actually reviewed so a later correction remains visible. |

## What the pilot established

A December exercise retained 273 provisional observations across two blocks. The review checked a restored copy without new network requests. This establishes a narrow recovery example. It leaves sustained collection, finality and wallet attribution separate questions. A transfer amount alone cannot identify a holder’s motive.

## Closing the gap between two known blocks

Suppose the collector retains blocks 100 and 104. A repair fetches 101 through 103. Each recovered block has to name its predecessor, beginning with the saved identity of 100. The final block must also match the parent recorded by 104. Three consecutive heights can still belong to the wrong branch. Checking both ends catches a plausible sequence that cannot actually reconnect the stored observations.

## Try the example

Compare a height-only gap detector with one that checks the expected block. Both see two heights. Only one detects the replacement. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/whale-intelligence.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/whale-intelligence.py
```

**Example output**

```text
No missing heights. Revisit block 100
```

<details>
<summary>Show the Python example</summary>

```python
stored = {100: "old", 101: "same"}
expected = {100: "replacement", 101: "same"}
missing = expected.keys() - stored.keys()
changed = [h for h in expected if stored.get(h) != expected[h]]
assert not missing and changed == [100]
print("No missing heights. Revisit block", changed[0])
```

</details>

---

**Related project** · [CryptoSystems](cryptosystems.md) · A correction has two clocks
