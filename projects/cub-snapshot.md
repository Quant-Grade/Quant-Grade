[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Cub Snapshot

**[Open Cub Snapshot](https://github.com/Quant-Grade/QG-Cub-Snapshot-)** · [Short example](#try-the-example)

**In the repository** · The packer counts a trailing newline after each note. The bear emoji costs four UTF-8 bytes plus that newline. The small example below measures the text alone.

## A useful briefing should know when to leave something out

Cub Snapshot turns selected project folders into a compact Markdown briefing. A reader gets the entry points, reviewed descriptions and a record of what the scan covered. The scarce resource is attention. An old explanation that sounds certain can cost more than an honest blank.

![Saved note → Source changed → Review again](../art/cub-snapshot.svg)

## From reviewed note to current briefing

A reviewed claim points to a specific source file and its content fingerprint. A later scan compares the file with the version the reviewer used. A match allows the note to travel with the briefing. A changed file remains discoverable, but the earlier claim needs another review. An unreadable file gets a different explanation because the scan never observed its contents.

The documented scanner limits directory depth and entry count. Its default Markdown budget is 28,000 UTF-8 bytes. The renderer can shorten lists and condense launcher information. When even the compact form cannot preserve the scope and essential notes, the caller has to reduce the selection or increase the budget.

| Component | What to check |
| --- | --- |
| **Scope** | Select roots explicitly and retain the counters for skipped or unreadable material. |
| **Briefing** | Choose reviewed claims whose evidence is current. Shorten navigation before sacrificing the scope statement. |
| **Receipt** | Validate the delivered bytes separately from the changing state of the original files. |

## What a verification record proves

A matching report and receipt establish that those output files agree. They cannot tell you whether a source changed after capture. For a consequential decision, compare the reviewed version with the current source as well. A later candidate can also pass structural checks and still fail a human review for missing meaning.

## A file list is a poor measure of coverage

A briefing could list ten files, read eight and quietly skip the two that matter. The finalizer records a status for each source. A document read completely in chunks can count as covered. A reference alone, a corrupt file or a denied read each gets a distinct status. The person relying on the briefing can then see exactly which part of the original question remains open.

## Try the example

Count bytes before adding a note. A multibyte character can make a seemingly short line exceed the remaining space. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/cub-snapshot.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/cub-snapshot.py
```

**Example output**

```text
3 characters, 5 bytes. The revision check comes first.
```

<details>
<summary>Show the Python example</summary>

```python
def include(note, reviewed, current, budget):
    if reviewed != current:
        return "review again"
    return "keep" if len(note.encode("utf-8")) <= budget else "too large"

assert include("ABC", 1, 1, 3) == "keep"
assert include("A→B", 1, 1, 3) == "too large"
assert include("ABC", 1, 2, 3) == "review again"
print("3 characters, 5 bytes. The revision check comes first.")
```

</details>

---

**Related project** · [NOVA Workshop](nova-workshop.md) · A reusable answer to a recurring bug
