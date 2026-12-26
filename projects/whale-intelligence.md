[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  Market data & on-chain research

# Whale Intelligence

**Did the funds move twice, or did the evidence change?**

A transfer first appears with one wallet leg. A second observation adds the other leg. Counting incoming messages would double the apparent activity.

![One leg → Second leg → One transfer](../art/whale-intelligence.svg)

The review queue groups transfer observations by chain, transaction and asset. An identical report leaves the revision alone. A changed report creates a new version and preserves the previous view. Ethereum event logs have a separate identity and chain status.

Reviewers can revisit what was visible when they first saw a transfer. A large movement alone says little about the owner’s intent.

---

[All projects](README.md) · Next in the guide → [API Registry & L2 Core](order-book.md)
