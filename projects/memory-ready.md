[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  AI agents & engineering tools

# Memory Ready

**How do you recover a write that lost its receipt?**

A document update succeeds. The process stops before it records the confirmation. Running the same update blindly could overwrite somebody else’s correction.

![Saved plan → Compare versions → Resume or stop](../art/memory-ready.svg)

Memory Ready links local document retrieval to a separate mission checkpoint. On recovery it compares the saved publication plan, generation and source fingerprints with the state it finds. A matching plan can be replayed. An unfamiliar correction stops automatic reconciliation.

Search can retrieve a useful old paragraph. The checkpoint still decides where the assignment resumes.

---

[All projects](README.md) · Next in the guide → [Builder Agent](builder-agent.md)
