![Quant-Grade by RaveBear. An engraved grizzly crosses a mountain ridge at sunset.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/quant-grade.png)

I’m RaveBear. I design AI systems and study crypto markets. I also work on a factory floor, which probably explains why my favorite question is **“What happens when it breaks halfway through?”**

A collector misses two minutes. An agent finishes a task but its test times out. A player opens a door and never gets the reply. I build software that can tell me what happened and what’s safe to do next.

**[27 illustrated projects](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [Run the Python examples](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/README.md) · [Browse the code](https://github.com/Quant-Grade/Quant-Grade/tree/main/examples)**

## What the chart leaves out

![Two price paths have the same open and close but visit the high and low in opposite order.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/auction-atlas.svg)

Put a target above the open and a stop below it. Both get touched inside a single candle. Which one hit first? I can make either answer fit the exact same chart. [See the two paths](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/auction-atlas.md) or [run the experiment](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/auction-atlas.py).

## Public code

- **[Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)** · Trace a report from market measurements to an optional local AI draft and a delivery decision.
- **[BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)** · Follow an OKX candle from live updates to a finalized record, then check for gaps.
- **[LaunchLens](https://github.com/Quant-Grade/LaunchLens-Birdeye)** · Open a saved Solana listing scan and inspect where sparse data limits the verdict.

## The Quant-Grade field guide

Each page includes a diagram, an engineering decision and a small example you can run offline. The examples isolate a single behavior from a larger system. I keep the underlying deployments and operational records private.

### Market data and on-chain research

[![CandleForge groups three missing minutes into two repair requests.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/candleforge-repair.svg)](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/candleforge.md)

| Project | Inside the build |
| --- | --- |
| [CandleForge](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/candleforge.md) | Find two missing minutes hidden inside a successful download. |
| [CryptoSystems](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cryptosystems.md) | Rebuild the minute a trader could see before late observations arrived. |
| [API Registry & Level 2 Order Book](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/order-book.md) | Compare a data provider’s contract with what happens when the best offer disappears. |
| [Whale Intelligence](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/whale-intelligence.md) | Reconcile transfer reports when the chain replaces a block at the same height. |

### Quantitative experiments

| Project | Inside the build |
| --- | --- |
| [Paper 100](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/paper-100.md) | Audit 100 paper accounts, including the one that never traded. |
| [RaveBear Market Agents](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/market-agents.md) | Follow a specialist’s proposal through rejection, simulated costs and settlement. |
| [Quant-Grade Visual Lab](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/visual-lab.md) | Tell an empty paper desk apart from a flat result or a missing ledger. |
| [NOVA Market Intelligence Ledger](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/forecast-ledger.md) | Grade an earlier forecast using its original trigger and deadline. |
| [Quant-Grade Algo Training](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/algo-training.md) | Understand why a higher score can still leave a model on the bench. |
| [Mathematical Auction Atlas](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/auction-atlas.md) | Build two price paths with identical candles and opposite outcomes. |
| [Sequence Research Archive](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/research-archive.md) | Separate an earlier crossing from a tie or a missing observation. |

### AI agents and memory

| Project | Inside the build |
| --- | --- |
| [RaveBear Agent Foundation](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/agent-foundation.md) | Resume a task with the right agent, accepted decision and document revision. |
| [Agent Foundation Archive](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/foundation-archive.md) | Find the seven files that changed between two 48-file inventories. |
| [Memory Ready](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/memory-ready.md) | Recover an interrupted update without overwriting a newer correction. |
| [Builder Agent](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/builder-agent.md) | Catch a script that exits successfully without producing the requested evidence. |
| [Intelligence Refinery](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/intelligence-refinery.md) | Combine exact and semantic search to find the source of an old fix. |
| [Cub Team](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-team.md) | Tie a reviewer’s approval to the exact work they saw. |
| [Cub Exchange · Cubs Meet Up](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-exchange.md) | Recover the last consistent handoff when two workers finish out of order. |
| [Mission Control Kernel](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/mission-control.md) | Check whether an agent refused the right task for the right reason. |
| [RaveBear Control Center](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/control-center.md) | Keep rehearsal data from passing for live activity on a seven-pane console. |
| [Cub Snapshot](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cub-snapshot.md) | Fit a project briefing into a byte budget and account for omitted material. |
| [NOVA Workshop](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-workshop.md) | Turn a recurring failure into a test the next builder can run. |

### Local software, games and publishing

[![CubForge chooses a tree when the player is equally close to two resources.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/cubforge-choice.svg)](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md)

| Project | Inside the build |
| --- | --- |
| [Customer-Owned AI · Business Workflows](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/local-ai.md) | Measure how much work a local invoice assistant leaves for the person checking its drafts. |
| [CubForge](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/cubforge.md) | Retry an action in a persistent game world without opening the same door twice. |
| [NOVA Frontier](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/nova-frontier.md) | Reproduce a draw-order bug that lets a character walk through a wall. |
| [Cub Social Crew](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/social-crew.md) | Decide which headline the market, network or release data actually supports. |
| [Quant-Grade Ecosystem](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/quant-grade.md) | Trace a finding from an experiment or scene to the exact revision behind a published claim. |
