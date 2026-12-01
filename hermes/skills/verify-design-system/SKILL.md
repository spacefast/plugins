---
name: verify-design-system
description: "Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections."
---

# Verify design application

Read [Hermes runtime](runtime.md) before using this skill. Use the hosted MCP connection, Hermes-owned OAuth, and Hermes approvals. Follow its host and file-transfer limits.

Use the connected Spacefast tools. When working in a checkout, preserve unrelated files and changes.

If a task requires an existing Space and its identity is unclear, use `choose_space` when available. Otherwise read the available Spaces through the advertised tools and ask the user to select the intended one. A selection does not approve publishing or other changes.

Read the MCP calls, approval, and work mode rules in [references.md](references.md) before a management operation.

1. Resolve the team and Space, then identify the exact complete source revision and matching built preview or version. Read Design system and Source edits in references.md.
2. Read Team Memories and Skills in references.md. Retrieve current standards, applicable memories, enabled team skills, and assets. Identify a stale `design.md` or preview before judging compliance; do not treat a missing standard as a pass.
3. Inspect affected pages, components, states, assets, and copy at representative desktop and mobile widths. Tie each finding to the saved rule, implementation location, and rendered evidence.
4. For a request that includes corrections, change authorized source, rebuild, and repeat affected visual checks. For review-only work, report findings without editing.
5. Report versions, areas checked, fixes and retests, unresolved gaps, and decisions. Verification does not authorize publication.
