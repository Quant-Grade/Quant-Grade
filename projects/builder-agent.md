[Quant-Grade](../README.md)  /  [Field guide](README.md)  /  AI agents & engineering tools

# Builder Agent

**A finished turn can contain a failed test**

The agent wrote a short Python check that slept for thirty seconds. Its execution budget was five. The turn was saved successfully even though the check timed out.

![5 s budget → 30 s requested → Timeout](../art/builder-agent.svg)

Builder extends the agent foundation with a way to run a small probe and collect structured execution evidence. A reviewer can inspect the process result separately from the record that the conversation advanced.

A time limit only controls duration. The runner uses the local user’s permissions, so the example makes no claim about isolating arbitrary code.

---

[All projects](README.md) · Next in the guide → [Cub Team](cub-team.md)
