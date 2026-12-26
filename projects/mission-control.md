[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  AI agents & engineering tools

# Mission Control Kernel

**When is rejection a passing test?**

A test submits work that should be rejected. The controller refuses it. The test passes, and the proposed work stays outside the accepted state.

![Invalid result → Reject → Test passes](../art/mission-control.svg)

The Python kernel keeps the worker result, audit and final decision separate. The persistent candidate records decisions so later reviews can trace why one version became current while another remained a proposal.

This is a development case study. A successful rejection test covers one decision path. It cannot establish that every recovery and scheduling case works.

---

[All projects](README.md) · Next in the guide → [Estate Control Center](control-center.md)
