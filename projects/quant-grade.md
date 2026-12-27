[Quant-Grade](../README.md) · [All projects](README.md) · Local software, games and publishing

# Quant-Grade Ecosystem

**Reading experiment** · Pick a number in a project note and follow it back to the experiment. Check the unit and population before comparing it with the output of the teaching example.

Related work in [Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-)

## How a finding earns a place in the field guide

Three kinds of work share the Quant-Grade name. Market research asks what was observable at a decision point. NOVA Frontier asks which version of a scene a reviewer actually saw. Editorial work decides how much of that evidence a reader needs to understand a claim. Each has its own review process.

![Three reviews for research, visual production and editorial work.](../art/quant-grade.svg)

## Follow a market claim into print

Start with a sweep of a prior extreme. Fix the reference period, the price boundary and the first time a crossing could be observed. Keep the definition that was selected before reviewing the outcome. If you try a different threshold afterward, give it a separate experiment.

A useful comparison from the research collection puts a two-hour extreme with a rejection wick and elevated activity alongside a three-touch level. The first has a frozen definition. The second can look equally convincing on the chart while still being a candidate. Their visual similarity tells you nothing about which one was specified in advance.

| Component | What to check |
| --- | --- |
| **Research** | An observation, its available time and an explicit condition for a failed comparison. |
| **Scene review** | A camera position, an asset revision and the overlap or motion being inspected. |
| **Editorial review** | A dated claim, the evidence behind it and the limit that should stay in the published wording. |

## The same rule on a drawing board

The Frontier review set contains 211 textures. A separate study contains 224. Picking the larger set would quietly replace the version a reviewer had actually assessed. For an editorial example I want the revision, the question it answers and the one observation that would change the conclusion.

## Try the example

Compare a draft against the exact revision its evidence names. Change the revision alone and the claim goes back to review. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/quant-grade.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/quant-grade.py
```

**Example output**

```text
Revision 3 reviewed. Revision 4 needs its own review.
```

<details>
<summary>Show the Python example</summary>

```python
def ready(draft, review):
    fields = ("project", "revision", "question")
    return all(draft.get(k) and draft[k] == review.get(k) for k in fields)

review = dict(project="harbor", revision=3, question="depth")
assert ready(review.copy(), review)
newer = dict(review, revision=4)
assert not ready(newer, review)
print("Revision 3 reviewed. Revision 4 needs its own review.")
```

</details>

---

**Related project** · [NOVA Frontier](nova-frontier.md) · The renderer passed. The person still walked through the wall.
