[Quant-Grade](../README.md) · [All projects](README.md) · Local software, games and publishing

# Private Intelligence

**[Open Private Intelligence](https://github.com/Quant-Grade/QG-Private-Intelligence-)** · [Short example](#try-the-example)

**In the repository** · Submit the same issuer and invoice number twice with different line items that add to the same total. The second arrival looks like a duplicate to this exercise. The short example below isolates the unique reservation.

## What a pilot has to earn

A customer-owned workflow begins with a task a person already performs. For an invoice, the useful output is a reconciled draft or a specific exception the reviewer can resolve. I count the time spent checking, fixing and falling back to the original process. Ignoring that time makes even a poor prototype look fast.

![Two arrivals → One invoice → Check for duplicates](../art/local-ai.svg)

## The two-worker test

Reading the document and deciding whether to create a draft are separate operations. Both readers can parse the same amount correctly. The point of contention is the right to create a record. A single reservation for the invoice identity makes the second attempt observable before it can create another draft. An interrupted write needs reconciliation before anyone retries.

An offline comparison used eight routine items and four boundary cases per arm. The baseline cost 88 human minutes. The candidate cost 47, including eight minutes of review and seven of fallback. Seven routine outputs were usable on the first pass. The eighth still needed help. These were fictional tasks, so the difference is a measurement example, never a customer savings estimate.

| Component | What to check |
| --- | --- |
| **Intake** | Check the sender, invoice identity and arithmetic before reserving a draft. |
| **Exception handling** | Hold unknown write outcomes for reconciliation. Route incomplete documents to a person. |
| **Commissioning** | Repeat an ordinary case, a duplicate and a restore with the workflow owner present. |

## Handoff standard

The owner needs to reproduce the baseline, inspect the exceptions, stop processing and restore the earlier workflow. A wrong document revision, a request outside the user’s access and an invoice already reserved belong in the trial alongside ordinary examples.

## Try the example

Try the same synthetic invoice twice. An in-memory SQLite uniqueness constraint allows only one draft. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/local-ai.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/local-ai.py
```

**Example output**

```text
Two attempts, one draft worth 7200 cents.
```

<details>
<summary>Show the Python example</summary>

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE drafts (invoice TEXT PRIMARY KEY, cents INTEGER)")
for _ in range(2):
    db.execute("INSERT OR IGNORE INTO drafts VALUES (?, ?)", ("sample-1", 7200))
rows = db.execute("SELECT * FROM drafts").fetchall()
assert rows == [("sample-1", 7200)]
print("Two attempts, one draft worth 7200 cents.")
```

</details>

---

**Related project** · [Builder Agent](builder-agent.md) · The test ended. Did it pass?
