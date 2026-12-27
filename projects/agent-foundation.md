[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Agent Foundation

**[Open Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation)** · [Short example](#try-the-example)

**In the repository** · Compare **Edited checklist** with **New revision**. The same title can survive either change. The smaller example below checks three citations against one title.

## The smallest useful restart

A researcher should be able to return to an unfinished task, identify the exact document it used and continue from the last accepted decision. Recreating that behavior requires more than copying a conversation. The role, evidence and task revision each have to agree.

![Shared tools → Fresh workspace → Own checkpoint](../art/agent-foundation.svg)

## From a template to a committed turn

Provisioning binds an identity to a fresh home and the intended backend. At the start of a turn the runner claims a unique identifier. A bounded retrieval request can then bring back approved shared material alongside the agent’s own context. An artifact produced during that turn is separate from the decision to accept it.

Consider a document titled “Release checklist” that has changed twice. Matching the title alone would let a newer checklist take credit for an older review. The working tree ties source identity, revision and content together. The resume path also checks the mission revision. Finding a newer document does not by itself advance the work.

| Component | What to check |
| --- | --- |
| **Identity** | A role, runtime and home have to agree before an agent uses its tools. |
| **Source binding** | A citation identifies the record, revision and content used for a claim. |
| **Completion** | The matching turn receipt and a valid checkpoint support recovery. Synchronization alone cannot claim completion. |

## A duplicate is a recovery problem

If the caller loses a response after work has been committed, the previous turn identity is the place to look. Repeating the work under a fresh identifier may create a second result. The archived distribution and later implementation differ here, which is why this guide preserves both perspectives.

## Try the example

Check three citations against the same document title. Only the complete source identity matches. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/agent-foundation.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/agent-foundation.py
```

**Example output**

```text
Only citation 3 names the reviewed edition.
```

<details>
<summary>Show the Python example</summary>

```python
expected = ("guide", 3, "edition-c")
citations = [("guide", 2, "edition-b"), ("guide", 3, "edition-b"), expected]
accepted = [item == expected for item in citations]
assert accepted == [False, False, True]
print("Only citation 3 names the reviewed edition.")
```

</details>

---

**Related project** · [Agent Foundation Archive](foundation-archive.md) · Which version of an agent can you actually recover?
