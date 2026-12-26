![Quant-Grade by RaveBear. An engraved grizzly crosses a mountain ridge at sunset.](art/quant-grade.png)

I’m RaveBear. I design AI systems and study crypto markets. I also work on a factory floor, which probably explains why my favorite question is **“What happens when it breaks halfway through?”**

A collector misses two minutes. An agent finishes a task but its test times out. A player opens a door and never gets the reply. I build software that can tell me what happened and what’s safe to do next.

## Start here

| Project | The engineering problem |
| --- | --- |
| [CandleForge](projects/candleforge.md) | A successful download left a hole in the chart. Which minutes should we ask for again? |
| [Whale Intelligence](projects/whale-intelligence.md) | Two reports describe one transfer. How do we preserve the correction without counting it twice? |
| [Paper 100](projects/paper-100.md) | A hundred simulated accounts lost money in aggregate. Can we trace the result back to each decision? |
| [Agent Foundation](projects/agent-foundation.md) | How do we give a new agent the team’s tools while keeping everyone’s history separate? |
| [CubForge](projects/cubforge.md) | A lost reply should never turn “open the door” into “close it again.” |

**[Explore all 25 illustrated case studies →](projects/README.md)**

## Public code

- **[Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)** · Trace a report from market measurements to an optional local AI draft and a delivery decision.
- **[BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)** · Follow an OKX candle from live updates to a finalized record, then check for gaps.
- **[LaunchLens](https://github.com/Quant-Grade/LaunchLens-Birdeye)** · Open a saved Solana listing scan and inspect where sparse data limits the verdict.

## A replay problem I keep coming back to

![Two price paths have the same open and close but visit the high and low in opposite order.](art/auction-atlas.svg)

If a candle touches both boundaries, the order matters. A finished chart can hide the one detail the experiment needs. [See the Auction Atlas example](projects/auction-atlas.md).

The case studies explain the designs and selected historical experiments. The illustrations use examples in place of live screens. Private implementations and datasets stay off this page.
