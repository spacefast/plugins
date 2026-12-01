---
name: share-space
description: "Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task."
---

# Share with the right people

Read [Hermes runtime](runtime.md) before using this skill. Use the hosted MCP connection, Hermes-owned OAuth, and Hermes approvals. Follow its host and file-transfer limits.

Use the connected Spacefast tools. When working in a checkout, preserve unrelated files and changes.

If a task requires an existing Space and its identity is unclear, use `choose_space` when available. Otherwise read the available Spaces through the advertised tools and ask the user to select the intended one. A selection does not approve publishing or other changes.

Read the MCP calls, approval, and work mode rules in [references.md](references.md) before a management operation.

1. Resolve the Space and the requested audience. Preserve access outside that request.
2. Read **Share** in [references.md](references.md). Read current access before changing it.
3. Apply the narrowest access change that meets the request. Verify the intended actor and path.
4. For a share link, verify the intended visitor experience and report its scope and expiry.
