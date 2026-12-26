[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  AI agents & engineering tools

# RaveBear Agent Foundation

**What should a new agent inherit?**

A new researcher needs the same tools as the rest of the team. Copying a previous researcher’s entire working directory would also give it the wrong history.

![Shared tools → Fresh workspace → Own checkpoint](../art/agent-foundation.svg)

Foundation creates a fresh working area from a role template. It keeps private memory separate from approved shared references. A versioned checkpoint records the assignment so a restart can recover the work without relying on whichever passage ranks first in search.

The earlier distribution is a historical snapshot. Later changes tightened how a source is identified and how duplicate turns are handled. The archive and the working tree represent different stages of one project.

---

[All projects](README.md) · Next in the guide → [Memory Ready](memory-ready.md)
