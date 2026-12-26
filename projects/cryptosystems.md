[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  Market data & on-chain research

# CryptoSystems

**What happens when a trade arrives late?**

A minute closes. One more trade comes in with a timestamp inside it. Saving that trade as the new minute would wipe out everything that arrived on time.

![Closed minute → Late trade → Rebuild from rows](../art/cryptosystems.svg)

The collection includes historical reconstruction and live market data research. Its microstructure collector retains individual observations and marks affected minutes for a rebuild. The rebuilt summary carries observation counts and timing so a downstream reader can tell when it became available.

If the original records have expired or disagree, the collector can refuse the replacement. A plausible total is a poor substitute for a recoverable one.

---

[All projects](README.md) · Next in the guide → [Whale Intelligence](whale-intelligence.md)
