[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  Market data & on-chain research

# API Registry & L2 Core

**Can the order book be checked before it goes live?**

A provider can document a feed without proving that a particular implementation consumes it correctly.

![Test snapshot → Check top 10 → Bid and offer](../art/order-book.svg)

The registry organizes Kraken spot channel contracts by purpose, including trades, order books and heartbeats. A separate offline component builds a single instrument’s order book from recorded test inputs. It uses decimal arithmetic and checks the venue checksum before reporting the best bid, best offer and spread.

Only the top ten levels on each side enter this checksum. A passing example leaves deeper levels and live network behavior untested.

---

[All projects](README.md) · Next in the guide → [Paper 100](paper-100.md)
