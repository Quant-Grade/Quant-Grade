[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Memory Core

**[Open Memory Core](https://github.com/Quant-Grade/QG-Memory-Core)** · [Short example](#try-the-example)

**In the repository** · Watch the document and search index advance independently of the mission checkpoint. The example below narrows recovery to the document and its pending write.

## How a correction survives a restart

The local document store accepts a correction as a new revision. Readers can ask for the current view or examine history. The assignment has a separate checkpoint. Changing a paragraph in the knowledge base should never advance the assignment that happens to mention it.

![Saved plan → Compare versions → Resume or stop](../art/memory-ready.svg)

## The gap between two writes

The publisher stages a plan against the current generation and saves an identifier for its contents. It updates the document store, records the resulting generation and clears the pending plan. A crash can fall between any two of those writes. On recovery the useful question is whether the observed generation and content agree with the original plan.

If the store is still at the original version, the operation may be eligible to run. If it already contains the expected replacement, reconcile the missing confirmation. If a different author has supplied a third revision, preserve it and stop. Even a perfectly repeatable operation can be wrong when the starting document has changed.

| Component | What to check |
| --- | --- |
| **Document import** | Keep the source revision, owner and correction history together. |
| **Retrieval** | Separate current and historical views. A hybrid index must correspond to the intended generation. |
| **Continuity** | A saved mission revision tells the next session where to resume even if search results change. |

## A search result can outlive the watcher

The source includes separate health, synchronization, search and resume paths. The documented watcher can be stale after 180 seconds. A successful search can still return yesterday’s indexed passage. For a time-sensitive question, inspect the source revision and the last successful ingestion independently.

## Try the example

Compare three states after an interrupted publication. The third case preserves a competing update. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/memory-ready.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/memory-ready.py
```

**Example output**

```text
eligible to retry | reconcile receipt | hold for review
```

<details>
<summary>Show the Python example</summary>

```python
def recover(current, before, after):
    if current == after:
        return "reconcile receipt"
    if current == before:
        return "eligible to retry"
    return "hold for review"

cases = [(4, "draft"), (5, "corrected"), (5, "another edit")]
result = [recover(state, cases[0], cases[1]) for state in cases]
assert result == ["eligible to retry", "reconcile receipt", "hold for review"]
print(*result, sep=" | ")
```

</details>

---

**Related project** · [Intelligence Refinery](intelligence-refinery.md) · Finding a fix is only the first half of reuse
