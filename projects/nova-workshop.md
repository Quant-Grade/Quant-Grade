[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# NOVA Workshop

**[Open NOVA Workshop](https://github.com/Quant-Grade/QG-NOVA-Workshop-)** · [Short example](#try-the-example)

**In the repository** · Select **Broken control**. The suite reports both required cases but lets a deliberately broken sample through. The short example below checks coverage alone.

## A reusable answer to a recurring bug

NOVA Workshop is an engineering reference assembled from mechanisms found across earlier projects. It connects a failure someone can recognize with the code pattern, the conditions under which it was useful and a test that would expose an incomplete repair.

![Exit code 0 → Zero tests → Investigate](../art/nova-workshop.svg)

## The zero-test problem

A command can exit normally after discovering no tests. A summary built from the exit status alone can then report success. The proposed repair makes the discovered count, executed count, failure count and final verdict come from the same evaluation. The most informative test is an intentionally empty selection that must be refused.

The catalog also preserves supporting roles. One entry for external evidence import has 19 supporting mechanisms and zero primary assignments. Searching only the primary column would report an empty result even though all 19 records are present. The source review reconciled 227 unique mechanism identifiers across two tables into 20 capabilities.

| Component | What to check |
| --- | --- |
| **Search** | Locate the capability by primary and supporting assignments. |
| **Review** | Read the conditions under which the mechanism was previously demonstrated. |
| **Transfer** | Repeat the failure and its negative control in the target project before claiming success. |

## The difference between a repair and a plan

Eleven repair specifications describe what an improved implementation should do. They are candidates. To give one credit in another project, reproduce the original failure on that target, apply the change and rerun the same case. A test record from a different installation is a useful lead.

## When both runtimes use the same name

One collection of 33 engineering notes covers a bridge between two runtimes. Both can expose packages under the same import name. In one Python process the result can depend on which package loaded first. The bridge runs the stages in separate processes, records what crossed the boundary and lets the originating side check the returned result. The lesson travels well to migration work where two versions of a library have to coexist.

## Try the example

Compare an empty run, a partial run and a complete run with the same process exit code. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/nova-workshop.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/nova-workshop.py
```

**Example output**

```text
Empty, partial, complete [False, False, True]
```

<details>
<summary>Show the Python example</summary>

```python
def complete(found, ran, failed, exit_code):
    return found > 0 and ran == found and failed == 0 and exit_code == 0

outcomes = [complete(n, k, 0, 0) for n, k in [(0, 0), (4, 3), (4, 4)]]
assert outcomes == [False, False, True]
print("Empty, partial, complete", outcomes)
```

</details>

---

**Related project** · [Cub Snapshot](cub-snapshot.md) · A useful briefing should know when to leave something out
