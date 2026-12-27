![Quant-Grade by RaveBear. An engraved grizzly crosses a mountain ridge at sunset.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/quant-grade.png)

# RaveBear · Quant-Grade

I’m Matthew, the architect behind Quant-Grade. I work on a factory floor and run an independent engineering lab around it. I build **market data systems, quantitative experiments and AI agents**. I also build games, which have a funny way of finding the same bugs.

My favorite question is **“What happens when it breaks halfway through?”**

**[Explore 27 illustrated studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)** · [Run the offline examples](https://github.com/Quant-Grade/Quant-Grade/blob/main/examples/README.md) · [Read the code below](#public-code)

## Three ways into the lab

**[CandleForge](https://github.com/Quant-Grade/QG-CandleForge-) · Data infrastructure**  
Two exchanges miss the same minute. A comparison between them finds nothing wrong. Build the calendar first, repair seven holes and see why one candle still has two closing prices.

**[Paper 100](https://github.com/Quant-Grade/QG-Paper-100) · Quantitative research**  
In the offline demo a hundred accounts share a clock. Ninety trade. All one hundred can learn. Move the clock from minute 27 to 29 and see which part of the evidence was missing.

**[CubForge](https://github.com/Quant-Grade/QG-CubForge-) · Multiplayer worlds**  
A player takes a lantern. The world remembers. The reply goes missing. Play *Lantern Run* offline, then trace the retry that keeps a second lantern out of the inventory.

## Where the work connects

![Agent Builder extends Agent Foundation. Visual Lab reads Market Agents ledgers. The other pairs share research questions.](art/connections.svg)

[Agent Builder](https://github.com/Quant-Grade/QG-Agent-Builder) builds on [Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation) to run engineering checks. [Visual Lab](https://github.com/Quant-Grade/QG-Visual-Lab-) takes read-only snapshots from two [Market Agents](https://github.com/Quant-Grade/QG-Market-Agents-) ledgers. Dashed lines mark questions that recur in separate projects. For instance, Paper 100 and Visual Lab both need to distinguish an attempt from a scored outcome.

<details>
<summary><strong>Follow a problem across the lab</strong></summary>

- **Reconstruct a market event.** [Data Collector](https://github.com/Quant-Grade/QG-Data-Collector) separates the time of a trade from its arrival. [Whale Intelligence](https://github.com/Quant-Grade/QG-Whale-Intelligence) follows a blockchain transfer when the block itself changes. [Auction Atlas](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/auction-atlas.md) shows how two paths can produce the same candle.
- **Challenge a research result.** [NOVA Market Ledger](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-) checks which claim was on record. [Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-) keeps the experiment where better forecasts still led to worse decisions.
- **Resume an agent’s work.** [Memory Core](https://github.com/Quant-Grade/QG-Memory-Core) preserves revisions. [Cub Snapshot](https://github.com/Quant-Grade/QG-Cub-Snapshot-) limits what enters the next briefing. [Cub Nexus](https://github.com/Quant-Grade/QG-Cub-Nexus-) recovers a handoff. [Cub Team](https://github.com/Quant-Grade/QG-Cub-Team-) asks whether the reviewer saw the current revision of a patch.
- **Decide when to trust a result.** [Mission Kernel](https://github.com/Quant-Grade/QG-Mission-Kernel-) separates completion from acceptance. [Control Center](https://github.com/Quant-Grade/QG-Control-Center) shows what an operator can still establish after a worker disappears. [NOVA Workshop](https://github.com/Quant-Grade/QG-NOVA-Workshop-) collects failures worth reproducing.

</details>

## Public code

- **[Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)** · Trace a report from market measurements to an optional local AI draft and a delivery decision.
- **[BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)** · Follow an OKX candle from live updates to a finalized record, then check for gaps.
- **[LaunchLens](https://github.com/Quant-Grade/LaunchLens-Birdeye)** · Open a saved Solana listing scan and inspect where sparse data limits the verdict.

## How I work

I set the research questions, design the systems and decide what passes review. I direct AI agents through implementation, testing and documentation. The field guide distinguishes design records, source inspections and historical runs. The public exercises let you test individual decisions with small inputs. I keep operational data, private infrastructure and trading logic out of the walkthroughs.

For a business workflow, start with **[Private Intelligence](https://github.com/Quant-Grade/QG-Private-Intelligence-)**. Two workers receive the same invoice. Before talking about models, I want to know who can create the draft, who can correct it and how we recover an interrupted write.

If you want to compare approaches, bring me a case that breaks one of the public examples. The most useful report includes a small synthetic input, what you expected and what actually happened.
