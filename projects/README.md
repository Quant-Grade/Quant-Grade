[Quant-Grade](../README.md) · [Python examples](../examples/README.md)

# The Quant-Grade field guide

I start with a failure I can reproduce. A gap in a chart, a reply that never came back, a forecast that only looks obvious after the fact. These 27 studies walk through the decisions that follow.

[See the ecosystem map](../README.md#where-the-work-connects) · [Run every example](../examples/README.md)

**Follow a problem across projects**

These are reading routes. Each linked study stands on its own. Use **Repo** to open a standalone project with its own cases and tests. Each study also has a short Python example you can run from this guide. The two exercises may use different data or test different parts of the design.

- **Can I trust this minute?** [Collect candles](candleforge.md) → [replay late trades](cryptosystems.md) → [check the price path](auction-atlas.md) → [settle a paper account](paper-100.md).
- **Can another agent take over?** [Identify the revision](agent-foundation.md) → [recover a handoff](cub-exchange.md) → [review the work](cub-team.md) → [check the operator display](control-center.md).
- **Can I reproduce what I saw?** [Replay a player action](cubforge.md) → [check the scene layers](nova-frontier.md) → [tie the finding to a revision](quant-grade.md).

## How to read the evidence

The studies draw on project packages, selected source files and recorded experiments. The source column identifies the material behind each design. The implementation notes describe selected code paths and design records. They do not establish the current health of a deployed system. Historical counts belong to individual experiments. The linked Python examples use small, self-contained inputs so you can inspect a rule without access to a running service.

## Market data and on-chain research

| Project | Engineering question or finding | Source |
| --- | --- | --- |
| [CandleForge](candleforge.md) · [Repo](https://github.com/Quant-Grade/QG-CandleForge-) | Download the holes, then prove they closed | Source and notes |
| [Data Collector](cryptosystems.md) · [Repo](https://github.com/Quant-Grade/QG-Data-Collector) | A correction has two clocks | Source and notes |
| [API Registry & Level 2 Order Book](order-book.md) | Two different jobs behind a market feed | Source and notes |
| [Whale Intelligence](whale-intelligence.md) · [Repo](https://github.com/Quant-Grade/QG-Whale-Intelligence) | One transaction, several accounts of it | Source and notes |

## Quantitative experiments

| Project | Engineering question or finding | Source |
| --- | --- | --- |
| [Paper 100](paper-100.md) · [Repo](https://github.com/Quant-Grade/QG-Paper-100) | An account for each experiment | Experiment records |
| [Market Agents](market-agents.md) · [Repo](https://github.com/Quant-Grade/QG-Market-Agents-) | A proposal is only the beginning | Source and notes |
| [Visual Lab](visual-lab.md) · [Repo](https://github.com/Quant-Grade/QG-Visual-Lab-) | How a scoreboard can mislead | Source and notes |
| [NOVA Market Ledger](forecast-ledger.md) · [Repo](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-) | Review the call as it was written | Experiment records |
| [Algorithm Lab](algo-training.md) · [Repo](https://github.com/Quant-Grade/QG-Algorithm-Lab-) | Keep the experiments that said no | Experiment records |
| [Mathematical Auction Atlas](auction-atlas.md) | An interval tells you less than a path | Source and notes |
| [Sequence Research Archive](research-archive.md) | Reconstruct the decision before computing the outcome | Experiment records |

## AI agents and memory

| Project | Engineering question or finding | Source |
| --- | --- | --- |
| [Agent Foundation](agent-foundation.md) · [Repo](https://github.com/Quant-Grade/QG-Agent-Foundation) | The smallest useful restart | Source and notes |
| [Agent Foundation Archive](foundation-archive.md) | Which version of an agent can you actually recover? | Archive comparison |
| [Memory Core](memory-ready.md) · [Repo](https://github.com/Quant-Grade/QG-Memory-Core) | How a correction survives a restart | Source and notes |
| [Agent Builder](builder-agent.md) · [Repo](https://github.com/Quant-Grade/QG-Agent-Builder) | The test ended. Did it pass? | Source and notes |
| [Intelligence Refinery](intelligence-refinery.md) | Finding a fix is only the first half of reuse | Design records |
| [Cub Team](cub-team.md) · [Repo](https://github.com/Quant-Grade/QG-Cub-Team-) | Who signs off on which version? | Source and notes |
| [Cub Nexus](cub-exchange.md) · [Repo](https://github.com/Quant-Grade/QG-Cub-Nexus-) | How two workers share one handoff | Source and notes |
| [Mission Kernel](mission-control.md) · [Repo](https://github.com/Quant-Grade/QG-Mission-Kernel-) | A correct refusal can be a passing result | Test and recovery records |
| [Control Center](control-center.md) · [Repo](https://github.com/Quant-Grade/QG-Control-Center) | What the operator sees when evidence is missing | Source and notes |
| [Cub Snapshot](cub-snapshot.md) · [Repo](https://github.com/Quant-Grade/QG-Cub-Snapshot-) | A useful briefing should know when to leave something out | Source and notes |
| [NOVA Workshop](nova-workshop.md) · [Repo](https://github.com/Quant-Grade/QG-NOVA-Workshop-) | A reusable answer to a recurring bug | Engineering notes |

## Local software, games and publishing

| Project | Engineering question or finding | Source |
| --- | --- | --- |
| [Private Intelligence](local-ai.md) · [Repo](https://github.com/Quant-Grade/QG-Private-Intelligence-) | What a pilot has to earn | Design records |
| [CubForge](cubforge.md) · [Repo](https://github.com/Quant-Grade/QG-CubForge-) | A shared world has to remember what happened | Source and notes |
| [NOVA Frontier](nova-frontier.md) | The renderer passed. The person still walked through the wall. | Design records |
| [Cub Social Crew](social-crew.md) | Three editorial roles, three different standards of evidence | Source and notes |
| [Quant-Grade Ecosystem](quant-grade.md) | How a finding earns a place in the field guide | Design records |
