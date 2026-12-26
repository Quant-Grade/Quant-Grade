[Quant-Grade](../README.md) · [Illustrated field guide](../projects/README.md)

# 27 experiments you can run offline

Each script asks one small question about a larger project. The inputs are inside the file. Only Python 3.10 or newer and its standard library are needed. The demonstrations stand alone and never connect to a live account, market feed or model.

## Run the collection

From a terminal with Git and Python installed, get the public repository once.

```sh
git clone https://github.com/Quant-Grade/Quant-Grade.git
cd Quant-Grade
python -I -B examples/check_all.py
```

Use `python3` if that is how your system starts Python. The [runner](check_all.py) starts each script in a separate interpreter and stops on the first error. A complete run ends with `27 examples passed.` These checks exercise the examples only.

## Try changing one thing

Run `python examples/paper-100.py`. The outcome ends at minute 27, but the last input arrives at 29. In a local copy, change the receipt time to 28 and run the script again. The original assertion should fail. Predict the four eligibility values before updating the assertion.

## Market data and on-chain research

| Study | Python | Experiment |
| --- | --- | --- |
| [CandleForge](../projects/candleforge.md) | [candleforge.py](candleforge.py) | Find an internal two-minute gap even though the last requested minute is already present. Fill it and repeat the comparison. |
| [CryptoSystems](../projects/cryptosystems.md) | [cryptosystems.py](cryptosystems.py) | Reconstruct volume at two cutoffs. The last observation is a duplicate delivery of the previous trade. |
| [API Registry & Level 2 Order Book](../projects/order-book.md) | [order-book.py](order-book.py) | Remove the best offer in a tiny book. Observe that the spread widens even though the bid did not move. |
| [Whale Intelligence](../projects/whale-intelligence.md) | [whale-intelligence.py](whale-intelligence.py) | Compare a height-only gap detector with one that checks the expected block. Both see two heights. Only one detects the replacement. |

## Quantitative experiments

| Study | Python | Experiment |
| --- | --- | --- |
| [Paper 100](../projects/paper-100.md) | [paper-100.py](paper-100.py) | A synthetic outcome ends at minute 27. Its final input arrives two minutes later. Try updating the model at both times. |
| [RaveBear Market Agents](../projects/market-agents.md) | [market-agents.py](market-agents.py) | Reconcile the recorded example in decimal units. A rejected proposal remains unscored. |
| [Quant-Grade Visual Lab](../projects/visual-lab.md) | [visual-lab.py](visual-lab.py) | A missing ledger, an empty desk and a flat result take different paths through the display. |
| [NOVA Market Intelligence Ledger](../projects/forecast-ledger.md) | [forecast-ledger.py](forecast-ledger.py) | Compare two complete event lists with the same events in different orders. The toy rule checks only ordering. |
| [Quant-Grade Algo Training](../projects/algo-training.md) | [algo-training.py](algo-training.py) | Compare two scores where larger is better. The arithmetic and the eligibility decision are separate checks. |
| [Mathematical Auction Atlas](../projects/auction-atlas.md) | [auction-atlas.py](auction-atlas.py) | Construct two contradictory paths and verify that their OHLC summaries are identical. |
| [Sequence Research Archive](../projects/research-archive.md) | [research-archive.py](research-archive.py) | Inspect three small windows. An earlier crossing, a same-minute tie and missing evidence lead to different classifications. |

## AI agents and memory

| Study | Python | Experiment |
| --- | --- | --- |
| [RaveBear Agent Foundation](../projects/agent-foundation.md) | [agent-foundation.py](agent-foundation.py) | Check three citations against the same document title. Only the complete source identity matches. |
| [Agent Foundation Archive](../projects/foundation-archive.md) | [foundation-archive.py](foundation-archive.py) | Compare a tiny manifest with a later revision. The example separates an edit from a newly added file. |
| [Memory Ready](../projects/memory-ready.md) | [memory-ready.py](memory-ready.py) | Compare three states after an interrupted publication. The third case preserves a competing update. |
| [Builder Agent](../projects/builder-agent.md) | [builder-agent.py](builder-agent.py) | Feed three synthetic results through a reviewer. A clean exit without the requested observation still fails the review. |
| [Intelligence Refinery](../projects/intelligence-refinery.md) | [intelligence-refinery.py](intelligence-refinery.py) | Combine two ranked lists. The shared document wins even though neither list placed it first. |
| [Cub Team](../projects/cub-team.md) | [cub-team.py](cub-team.py) | Change either the submitted text or the reference to the worker’s result. Only the intact chain passes. |
| [Cub Exchange · Cubs Meet Up](../projects/cub-exchange.md) | [cub-exchange.py](cub-exchange.py) | Walk backward through three synthetic rounds. The newest is incomplete, the second is inconsistent and the oldest is usable. |
| [Mission Control Kernel](../projects/mission-control.md) | [mission-control.py](mission-control.py) | Group three synthetic results under two scenario IDs. Count matched decisions separately from the planned scenarios. |
| [RaveBear Control Center](../projects/control-center.md) | [control-center.py](control-center.py) | Hold the same checks constant and vary the evidence source. A rehearsal should never look like a live observation. |
| [Cub Snapshot](../projects/cub-snapshot.md) | [cub-snapshot.py](cub-snapshot.py) | Count bytes before adding a note. A multibyte character can make a seemingly short line exceed the remaining space. |
| [NOVA Workshop](../projects/nova-workshop.md) | [nova-workshop.py](nova-workshop.py) | Compare an empty run, a partial run and a complete run with the same process exit code. |

## Local software, games and publishing

| Study | Python | Experiment |
| --- | --- | --- |
| [Customer-Owned AI · Business Workflows](../projects/local-ai.md) | [local-ai.py](local-ai.py) | Try the same synthetic invoice twice. An in-memory SQLite uniqueness constraint allows only one draft. |
| [CubForge](../projects/cubforge.md) | [cubforge.py](cubforge.py) | A player repeats an open request after losing the reply. The second call returns the stored outcome and leaves the world revision alone. |
| [NOVA Frontier](../projects/nova-frontier.md) | [nova-frontier.py](nova-frontier.py) | Reverse the order of a character and a wall. The final layer at an overlapping pixel changes even though the objects do not. |
| [Cub Social Crew](../projects/social-crew.md) | [social-crew.py](social-crew.py) | Two invented observations reproduce the documented directions of change. Check each measure before drafting a headline. |
| [Quant-Grade Ecosystem](../projects/quant-grade.md) | [quant-grade.py](quant-grade.py) | Compare a draft against the exact revision its evidence names. Change the revision alone and the claim goes back to review. |
