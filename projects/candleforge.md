[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  Market data & on-chain research

# CandleForge

**How many minutes did we actually save?**

A ten-minute download returns eight candles. The request succeeded. The chart still has two holes.

![10 expected → 8 stored → 2 to recover](../art/candleforge.svg)

CandleForge keeps one-minute candles by exchange in Parquet. Before repeating a request, it compares the timestamps already on disk with the interval the researcher asked for. The missing spans become the next requests. A local API and command line expose the remaining gaps.

I want to see the two missing minutes before comparing venues. Filling a gap with the last price would invent a quiet market.

---

[All projects](README.md) · Next in the guide → [CryptoSystems](cryptosystems.md)
