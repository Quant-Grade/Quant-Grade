![Quant-Grade by RaveBear. An engraved grizzly crosses a mountain ridge at sunset.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/quant-grade.png)

I’m RaveBear. I design AI systems and study crypto markets. I also work on a factory floor, which probably explains why my favorite question is **“What happens when it breaks halfway through?”**

A collector misses two minutes. An agent finishes a task but its test times out. A player opens a door and never gets the reply. I build software that can tell me what happened and what’s safe to do next.

**[19 public showcases](#the-quant-grade-field-guide) · [27 illustrated projects](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [Run the Python examples](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/README.md) · [Browse the code](https://github.com/Quant-Grade/Quant-Grade/tree/main/examples)**

## Three places to start

| Project | What you can try |
| --- | --- |
| [CandleForge](https://github.com/Quant-Grade/QG-CandleForge-) | Repair seven missing candles, then inspect two prices that still disagree. |
| [CubForge](https://github.com/Quant-Grade/QG-CubForge-) | Guide a cub through Briarfall. Lose a reply and retry the move without taking a second step. |
| [Paper 100](https://github.com/Quant-Grade/QG-Paper-100) | Advance a simulated clock and see why 90 fills can produce 100 learning updates. |

Open a repository and save **demo.html** to explore it offline. For the CubForge game, save **play.html**. The Python examples let you run your own inputs.

## What the chart leaves out

![Two price paths have the same open and close but visit the high and low in opposite order.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/auction-atlas.svg)

Put a target above the open and a stop below it. Both get touched inside a single candle. Which one hit first? I can make either answer fit the exact same chart. [See the two paths](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/auction-atlas.md) or [run the experiment](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/auction-atlas.py).

## Public code

- **[Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)** · Trace a report from market measurements to an optional local AI draft and a delivery decision.
- **[BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)** · Follow an OKX candle from live updates to a finalized record, then check for gaps.
- **[LaunchLens](https://github.com/Quant-Grade/LaunchLens-Birdeye)** · Open a saved Solana listing scan and inspect where sparse data limits the verdict.

## The Quant-Grade field guide

The project links open illustrated engineering notes. The **Code** column takes you to 19 standalone repositories with working examples and tests. The demos use sample inputs, and the operational data stays private.

### Market data and on-chain research

[![CandleForge groups three missing minutes into two repair requests.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/candleforge-repair.svg)](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/candleforge.md)

| Project | Inside the build | Code |
| --- | --- | --- |
| [CandleForge](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/candleforge.md) | Find two missing minutes hidden inside a successful download. | [Repository](https://github.com/Quant-Grade/QG-CandleForge-) |
| [Data Collector](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cryptosystems.md) | Rebuild the minute a trader could see before late observations arrived. | [Repository](https://github.com/Quant-Grade/QG-Data-Collector) |
| [API Registry & Level 2 Order Book](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/order-book.md) | Compare a data provider’s contract with what happens when the best offer disappears. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/order-book.py) |
| [Whale Intelligence](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/whale-intelligence.md) | Reconcile transfer reports when the chain replaces a block at the same height. | [Repository](https://github.com/Quant-Grade/QG-Whale-Intelligence) |

### Quantitative experiments

| Project | Inside the build | Code |
| --- | --- | --- |
| [Paper 100](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/paper-100.md) | Audit 100 paper accounts, including the one that never traded. | [Repository](https://github.com/Quant-Grade/QG-Paper-100) |
| [Market Agents](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/market-agents.md) | Follow a specialist’s proposal through rejection, simulated costs and settlement. | [Repository](https://github.com/Quant-Grade/QG-Market-Agents-) |
| [Visual Lab](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/visual-lab.md) | Tell an empty paper desk apart from a flat result or a missing ledger. | [Repository](https://github.com/Quant-Grade/QG-Visual-Lab-) |
| [NOVA Market Ledger](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/forecast-ledger.md) | Grade an earlier forecast using its original trigger and deadline. | [Repository](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-) |
| [Algorithm Lab](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/algo-training.md) | Understand why a higher score can still leave a model on the bench. | [Repository](https://github.com/Quant-Grade/QG-Algorithm-Lab-) |
| [Mathematical Auction Atlas](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/auction-atlas.md) | Build two price paths with identical candles and opposite outcomes. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/auction-atlas.py) |
| [Sequence Research Archive](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/research-archive.md) | Separate an earlier crossing from a tie or a missing observation. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/research-archive.py) |

### AI agents and memory

| Project | Inside the build | Code |
| --- | --- | --- |
| [Agent Foundation](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/agent-foundation.md) | Resume a task with the right agent, accepted decision and document revision. | [Repository](https://github.com/Quant-Grade/QG-Agent-Foundation) |
| [Agent Foundation Archive](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/foundation-archive.md) | Find the seven files that changed between two 48-file inventories. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/foundation-archive.py) |
| [Memory Core](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/memory-ready.md) | Recover an interrupted update without overwriting a newer correction. | [Repository](https://github.com/Quant-Grade/QG-Memory-Core) |
| [Agent Builder](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/builder-agent.md) | Catch a script that exits successfully without producing the requested evidence. | [Repository](https://github.com/Quant-Grade/QG-Agent-Builder) |
| [Intelligence Refinery](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/intelligence-refinery.md) | Combine exact and semantic search to find the source of an old fix. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/intelligence-refinery.py) |
| [Cub Team](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-team.md) | Tie a reviewer’s approval to the exact work they saw. | [Repository](https://github.com/Quant-Grade/QG-Cub-Team-) |
| [Cub Nexus](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-exchange.md) | Recover the last consistent handoff when two workers finish out of order. | [Repository](https://github.com/Quant-Grade/QG-Cub-Nexus-) |
| [Mission Kernel](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/mission-control.md) | Check whether an agent refused the right task for the right reason. | [Repository](https://github.com/Quant-Grade/QG-Mission-Kernel-) |
| [Control Center](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/control-center.md) | Keep rehearsal data from passing for live activity on a seven-pane console. | [Repository](https://github.com/Quant-Grade/QG-Control-Center) |
| [Cub Snapshot](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-snapshot.md) | Fit a project briefing into a byte budget and account for omitted material. | [Repository](https://github.com/Quant-Grade/QG-Cub-Snapshot-) |
| [NOVA Workshop](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-workshop.md) | Turn a recurring failure into a test the next builder can run. | [Repository](https://github.com/Quant-Grade/QG-NOVA-Workshop-) |

### Local software, games and publishing

[![CubForge chooses a tree when the player is equally close to two resources.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/cubforge-choice.svg)](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md)

| Project | Inside the build | Code |
| --- | --- | --- |
| [Private Intelligence](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/local-ai.md) | Measure how much work a local invoice assistant leaves for the person checking its drafts. | [Repository](https://github.com/Quant-Grade/QG-Private-Intelligence-) |
| [CubForge](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md) | Retry an action in a persistent game world without opening the same door twice. | [Repository](https://github.com/Quant-Grade/QG-CubForge-) |
| [NOVA Frontier](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-frontier.md) | Reproduce a draw-order bug that lets a character walk through a wall. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/nova-frontier.py) |
| [Cub Social Crew](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/social-crew.md) | Decide which headline the market, network or release data actually supports. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/social-crew.py) |
| [Quant-Grade Ecosystem](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/quant-grade.md) | Trace a finding from an experiment or scene to the exact revision behind a published claim. | [Example](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/quant-grade.py) |
