![Quant-Grade by RaveBear. An engraved grizzly crosses a mountain ridge at sunset.](https://raw.githubusercontent.com/Quant-Grade/Quant-Grade/main/art/quant-grade.png)

# RaveBear · Quant-Grade

I’m Matthew, aka RaveBear. I work on a factory floor. After my shift I build Quant-Grade, an independent lab for **market data, simulations and AI agents**. I build games here too. A player who clicks twice can teach you a lot about recovery.

My favorite question is **“What happens when it breaks halfway through?”**

**[Explore 27 illustrated studies](projects/README.md)** · [Run the Python examples](examples/README.md) · [Inspect the code](#public-code) · [Explore a local AI workflow](https://github.com/Quant-Grade/QG-Private-Intelligence-)

## Three ways into the lab

**[CandleForge](https://github.com/Quant-Grade/QG-CandleForge-) · Data infrastructure**  
Two exchanges miss 09:05. Comparing the feeds hides the shared gap. Use a calendar to recover seven missing records, then find the closing price that still has two answers.

**[Paper 100](https://github.com/Quant-Grade/QG-Paper-100) · Quantitative research**  
Compare minutes 27 and 29. Both show 90 simulated fills. When the outcome arrives, all 100 accounts qualify for an update, including the ten that skipped entry. The demo counts eligibility without training a model.

**[CubForge](https://github.com/Quant-Grade/QG-CubForge-) · Multiplayer worlds**  
Lose a reply in *Lantern Run*. Retry the move and watch the counter stay put. Then give two players one lantern in a separate replay and see which requests change the world.

## Where the work connects

![Agent Builder extends Agent Foundation. Visual Lab reads Market Agents ledgers. The other pairs share research questions.](art/connections.svg)

[Agent Builder](https://github.com/Quant-Grade/QG-Agent-Builder) builds on [Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation) to run engineering checks. [Visual Lab](https://github.com/Quant-Grade/QG-Visual-Lab-) takes read-only snapshots from two [Market Agents](https://github.com/Quant-Grade/QG-Market-Agents-) ledgers. Dashed lines mark questions that recur in separate projects. For instance, Paper 100 and Visual Lab both need to distinguish an attempt from a scored outcome.

<details>
<summary><strong>Follow a problem across the lab</strong></summary>

- **Reconstruct a market event.** [Data Collector](https://github.com/Quant-Grade/QG-Data-Collector) separates the time of a trade from its arrival. [Whale Intelligence](https://github.com/Quant-Grade/QG-Whale-Intelligence) follows a blockchain transfer when the block itself changes. [Auction Atlas](projects/auction-atlas.md) shows how two paths can produce the same candle.
- **Challenge a research result.** [NOVA Market Ledger](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-) checks which claim was on record. [Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-) keeps the experiment where better forecasts still led to worse decisions.
- **Resume an agent’s work.** [Memory Core](https://github.com/Quant-Grade/QG-Memory-Core) preserves revisions. [Cub Snapshot](https://github.com/Quant-Grade/QG-Cub-Snapshot-) limits what enters the next briefing. [Cub Nexus](https://github.com/Quant-Grade/QG-Cub-Nexus-) recovers a handoff. [Cub Team](https://github.com/Quant-Grade/QG-Cub-Team-) asks whether the reviewer saw the current revision of a patch.
- **Decide when to trust a result.** [Mission Kernel](https://github.com/Quant-Grade/QG-Mission-Kernel-) separates completion from acceptance. [Control Center](https://github.com/Quant-Grade/QG-Control-Center) shows what an operator can still establish after a worker disappears. [NOVA Workshop](https://github.com/Quant-Grade/QG-NOVA-Workshop-) collects failures worth reproducing.

</details>

## Public code

- **[Market Desk](https://github.com/Quant-Grade/Quant-Grade-Market-Desk)** · Trace a report from market measurements to an optional local AI draft and a delivery decision.
- **[BTC Minute Collector](https://github.com/Quant-Grade/btc_1m_ohclv_WS)** · Follow an OKX candle from live updates to a finalized record, then check for gaps.
- **[LaunchLens](https://github.com/Quant-Grade/LaunchLens-Birdeye)** · Open a saved Solana listing scan and inspect where sparse data limits the verdict.

## How I work

I set the research questions, design the systems and decide what passes review. I direct AI agents through implementation, testing and documentation. The [field guide](projects/README.md) distinguishes design records, source inspections and historical runs. The public exercises let you test individual decisions with small inputs. I keep operational data, private infrastructure and trading logic out of the walkthroughs.

For a business workflow, start with **[Private Intelligence](https://github.com/Quant-Grade/QG-Private-Intelligence-)**. Two workers receive the same invoice. Before talking about models, I want to know who can create the draft, who can correct it and how we recover an interrupted write.

If you want to compare approaches, bring me a case that breaks one of the public examples. The most useful report includes a small synthetic input, what you expected and what actually happened.
