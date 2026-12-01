---
name: custom-domain
description: "Find, check, and register domains through Spacefast forms. Connect a domain the user owns to a Space, check DNS and HTTPS, or move its website to Spacefast. Preserve the existing site until the new destination works."
---

# Find or connect a domain

Read [Hermes runtime](runtime.md) before using this skill. Use the hosted MCP connection, Hermes-owned OAuth, and Hermes approvals. Follow its host and file-transfer limits.

Use the connected Spacefast tools. When working in a checkout, preserve unrelated files and changes.

If a task requires an existing Space and its identity is unclear, use `choose_space` when available. Otherwise read the available Spaces through the advertised tools and ask the user to select the intended one. A selection does not approve publishing or other changes.

Read the MCP calls, approval, and work mode rules in [references.md](references.md) before a management operation.

1. To find, check, or register a domain, or reopen registration status, call `show_domains`.
2. For domain search or registration, read **Find and register domains** in [references.md](references.md), including the fallback for servers without `show_domains`. A domain belongs to a team; it does not need a Space. Keep owner details in the App or dashboard form.
3. If the user only requests registration, finish with its status. Continue to Space setup only for a requested connection.
4. For a requested Space connection, resolve the Space and domain. Open the Space's domains view to read its current state.
5. Read **Set up a custom domain** in [references.md](references.md). Use the DNS values returned by Spacefast.
6. For an existing production domain, also read **Migrate DNS** before changing its destination.
7. Use Domain Connect when the result offers it. Otherwise, explain the exact provider change without claiming it already happened.
8. Report the domain as live only after DNS, HTTPS, and representative content checks succeed.
