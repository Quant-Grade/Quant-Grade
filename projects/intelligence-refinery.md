[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Intelligence Refinery

**Reading experiment** · Give two different failures the same error message. A useful search finds both. A useful repair still needs a test that distinguishes their causes.

Related work in [NOVA Workshop](https://github.com/Quant-Grade/QG-NOVA-Workshop-)

## Finding a fix is only the first half of reuse

The Intelligence Refinery organizes older code, review notes and engineering decisions so a researcher can find the original evidence again. A query might begin with a vague memory of a recovery rule. The useful answer is the source, its revision and the limits of the earlier test.

![Search prior work → Find the source → Check revision](../art/intelligence-refinery.svg)

## Two ways to find the same mechanism

A literal identifier is a strong starting point when the name is known. A paraphrase such as “recover a job after the reply went missing” can surface different material. The wider retrieval toolkit combines ranked keyword and semantic matches. The offline reader provides a separate literal route for working through a saved collection.

Grouping repeated material reduces the number of near-identical hits. The risk is merging two revisions that disagree. A corrected rule should preserve the earlier wording, its date and why the current version supersedes it. The selection step needs the revision history after the search has supplied candidates.

| Component | What to check |
| --- | --- |
| **Retrieval** | Rank literal matches and semantic candidates separately before combining their positions. |
| **Compression** | Group repeated material while retaining dates, contradictions and superseded versions. |
| **Reuse** | Recover the original document and test conditions before transferring an engineering conclusion. |

## When to reuse a result

Check the original failure, the environment in which it occurred, the precise change and the demonstration that the failure stopped. A useful archived repair can still be wrong for today’s target. The retrieval result explains where to investigate. An accepted mission checkpoint continues to determine where work resumes.

## Try the example

Combine two ranked lists. The shared document wins even though neither list placed it first. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/intelligence-refinery.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/intelligence-refinery.py
```

**Example output**

```text
Review the source for shared
```

<details>
<summary>Show the Python example</summary>

```python
from fractions import Fraction

rankings = [["identifier", "shared"], ["paraphrase", "shared"]]
scores = {}
for ranking in rankings:
    for rank, name in enumerate(ranking, 1):
        scores[name] = scores.get(name, 0) + Fraction(1, 60 + rank)
winner = max(scores, key=scores.get)
assert winner == "shared"
print("Review the source for", winner)
```

</details>

---

**Related project** · [Memory Ready](memory-ready.md) · How a correction survives a restart
