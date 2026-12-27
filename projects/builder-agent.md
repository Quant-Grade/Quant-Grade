[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Agent Builder

**[Open Agent Builder](https://github.com/Quant-Grade/QG-Agent-Builder)** · [Short example](#try-the-example)

**In the repository** · Compare **Complete report** with **Truncated**. The same passing line survives both captures. Below, three recorded turns show how a reviewer can check a claim without executing a script.

## The test ended. Did it pass?

The builder extends an agent with a small Python execution step. It gives the caller a record of which script ran, the outcome, elapsed time and captured output. That distinction matters when an agent can finish writing a report about a test that never reached its last assertion.

![5 s budget → 30 s requested → Timeout](../art/builder-agent.svg)

## From request to evidence

The backend checks the active turn and resolves the requested script against the workspace. The runner selects an interpreter and prepares a filtered environment. The return record distinguishes a completed process, an execution error and a time limit. A consumer should check the requested assertion as well as the exit status.

The documentation preserves a useful pair of trials. A decimal check completed normally. A thirty-second wait ran against a five-second budget and timed out. The surrounding agent recorded both turns. A dashboard that counts committed turns would show two successes while the engineering result contains only one successful check.

| Component | What to check |
| --- | --- |
| **Request** | The source checks the active turn, script location and allowed argument shape. |
| **Process** | The runner records elapsed time, exit status and whether output was shortened. |
| **Consumer** | A successful probe needs a completed process, the expected exit code and its assertion marker. |

## What the budget covers

The source separates output clipping from process termination. Clipping limits the saved excerpt. It does not cap all memory a process might use. A bounded call also makes no general promise about operating-system isolation. This example accepts recorded outcomes only and executes no supplied scripts.

## Try the example

Feed three synthetic results through a reviewer. A clean exit without the requested observation still fails the review. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/builder-agent.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/builder-agent.py
```

**Example output**

```text
3 recorded turns, 1 verified check
```

<details>
<summary>Show the Python example</summary>

```python
def passed(result):
    status, code, output, clipped = result
    return (status == "executed" and code == 0 and not clipped
            and "decimal check passed" in output.splitlines())

runs = [("executed", 0, "decimal check passed", False),
        ("timeout", -9, "", False), ("executed", 0, "", False)]
assert list(map(passed, runs)) == [True, False, False]
print("3 recorded turns, 1 verified check")
```

</details>

---

**Related project** · [RaveBear Agent Foundation](agent-foundation.md) · The smallest useful restart
