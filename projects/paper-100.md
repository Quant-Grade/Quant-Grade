[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  Quantitative experiments

# Paper 100

**Can you account for every simulated fill?**

The historical run recorded 412,342 decisions and 11,170 simulated fills across 100 accounts. The aggregate result was negative. I kept the run.

![Decision → Delayed fill → Later update](../art/paper-100.svg)

Ten numerical learning policies per instrument update in time order. Each account has its own cash, pending actions and learning history. The simulator delays fills and waits for observations to become available before using them to update a policy.

The useful result is a trail from decision to fill to update. A clean replay can explain a losing experiment just as precisely as a winning one.

---

[All projects](README.md) · Next in the guide → [RaveBear Market Agents](market-agents.md)
