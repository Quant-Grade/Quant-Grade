[Quant-Grade](../README.md) · [All projects](README.md) · AI agents and memory

# Control Center

**[Open Control Center](https://github.com/Quant-Grade/QG-Control-Center)** · [Short example](#try-the-example)

**In the repository** · Switch between **Worker gone**, **Sealed result** and **Timeout**. The guide example below focuses on a different distinction, whether the source was a rehearsal.

## What the operator sees when evidence is missing

RaveBear Control Center is a terminal console for checking work across agents, tasks, saved records and running processes. Its seven panes display different slices of the same refresh. An operator can inspect the evidence behind a result before deciding whether a task warrants intervention.

![Find record → Check origin → Show status](../art/control-center.svg)

## Read the status from the inside out

Start with the exact task and the producer expected to report it. Find the corresponding base record, then check the revision under review. A newer addendum can describe a correction while leaving the original decision unchanged. Selecting the newest file simply because it was modified last can give the wrong producer credit.

A missing reference leaves the assessment unknown. A failed required check can block the task. A passing exercise that relied on a fixture needs a visible qualifier. In the documented development snapshot, the interface could display a manifest comparison without making the outcome depend on it. Inspect that comparison separately.

| Component | What to check |
| --- | --- |
| **Evidence** | Find the original record from the expected producer rather than the most recent document. |
| **Refresh** | Distinguish a completed scan with no result from a scan that ran out of time. |
| **Decision** | Display the evidence category, the reason and any missing reference together. |

## Why a quiet window needs context

Each pane has a time budget. A slow scan may end before all sources are visible. The refresh history and abandoned-scan indicators help distinguish an uneventful period from a failed observation. A silent worker may still own a valid run window, so the display alone cannot justify starting a second worker.

## A folder can outlive the worker

An interrupted worker can leave a directory that looks exactly like an open assignment. The console checks whether the owning process is still alive before calling that assignment open. A sealed result remains sealed after the process exits. If the directory cannot be read, the console reports an unknown state. These cases call for different responses from the person on shift.

## Try the example

Hold the same checks constant and vary the evidence source. A rehearsal should never look like a live observation. This standalone Python example uses sample inputs and runs offline.

[Read the source](../examples/control-center.py) · [Run all 27 examples](../examples/README.md)

```sh
python examples/control-center.py
```

**Example output**

```text
unknown | blocked | fixture | observed
```

<details>
<summary>Show the Python example</summary>

```python
def view(reference, check, fixture):
    if not reference or check is None:
        return "unknown"
    if not check:
        return "blocked"
    return "fixture" if fixture else "observed"

cases = [(False, True, False), (True, False, False),
         (True, True, True), (True, True, False)]
labels = [view(*case) for case in cases]
assert labels == ["unknown", "blocked", "fixture", "observed"]
print(*labels, sep=" | ")
```

</details>

---

**Related project** · [Mission Control Kernel](mission-control.md) · A correct refusal can be a passing result
