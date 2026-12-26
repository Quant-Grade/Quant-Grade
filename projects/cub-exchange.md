[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  AI agents & engineering tools

# Cub Exchange

**What if two agents finish at once?**

Two workers reach the same output slot. One claims it. The second submission still contains useful evidence about the collision.

![Two writers → One slot → Check receipt](../art/cub-exchange.svg)

This file-based coordination workspace separates a submitted result from the receipt that makes it eligible for use. Readers can skip an interrupted write and recover an earlier complete checkpoint. Competing submissions remain available for investigation.

A file appearing in a folder proves only that something was written. Recovery depends on knowing which submission finished.

---

[All projects](README.md) · Next in the guide → [Mission Control Kernel](mission-control.md)
