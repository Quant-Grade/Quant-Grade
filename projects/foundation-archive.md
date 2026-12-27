[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Agent Foundation Archive

**Reading experiment** · A package comparison can show exactly what changed. Restoring the same task also needs an accepted checkpoint. Look for the point where those two checks part ways.

Related work in [Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation)

## Which version of an agent can you actually recover?

A distribution can look complete while combining reusable software, deployment records and a particular agent’s working state. This archive is useful because it contains a smaller, separately inventoried package inside the historical bundle. That gives the recovery exercise a precise scope.

![Of 48 compared members, 41 were identical and seven changed.](../art/foundation-archive.svg)

## Inspecting the package without launching it

The historical ZIP has 6,385 entries, including 5,052 files. The nested base distribution lists 48 code, test and documentation members in its manifest. A comparison begins with each member’s relative path. Two different directories can contain files with the same name, so choosing the first match by filename would give an unreliable answer.

The documented comparison with the subsequent working tree found 41 identical members and seven changes. The differences include the way an agent binds a citation to an exact source revision, repeated turn claims and the handling of a busy ingestion-status file. Those details matter more to a recovery decision than the date on the outer ZIP.

| Component | What to check |
| --- | --- |
| **Outer inventory** | Count members without treating an existing home as a reusable template. |
| **Nested distribution** | Match the manifest against the corresponding archived members, including their relative paths. |
| **Revision comparison** | Classify additions separately from changes to files common to both editions. |

## Why this gets a separate page

The archived release answers what could be recovered from that distribution. The working tree answers how the later implementation behaves. A historic test record can explain an earlier design decision, but it cannot qualify changes that came afterward. This guide deliberately leaves out saved homes and operational records.

## Try the example

Compare a tiny manifest with a later revision. The example separates an edit from a newly added file. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/foundation-archive.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/foundation-archive.py
```

**Example output**

```text
Changed ['core/reader'] Added ['docs/guide']
```

<details>
<summary>Show the Python example</summary>

```python
before = {"core/reader": "a", "tests/reader": "b"}
after = {"core/reader": "c", "tests/reader": "b", "docs/guide": "d"}
changed = sorted(k for k in before.keys() & after.keys() if before[k] != after[k])
added = sorted(after.keys() - before.keys())
assert changed == ["core/reader"] and added == ["docs/guide"]
print("Changed", changed, "Added", added)
```

</details>

---

**Related project** · [RaveBear Agent Foundation](agent-foundation.md) · The smallest useful restart
