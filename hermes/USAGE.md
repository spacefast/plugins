# Spacefast in Hermes

This distribution uses the hosted Spacefast MCP connection at `https://mcp.spacefast.com`.
Use only the tools Hermes advertises for that connection, with their current input schemas.
Operation names in the skills identify the requested operation; Hermes may prefix the tool
name. Use `skills_list` and `skill_view` for the bundled skills, named
`spacefast:<skill-name>`, such as `spacefast:edit-space`.

## Authentication and approvals

Use Hermes's native MCP OAuth setup described in [README.md](README.md). Once the server
is configured, the user can reconnect with `hermes mcp login spacefast` and check it with
`hermes mcp test spacefast`. Hermes owns token storage and refresh. Do not open credential
stores, dotenv files, browser profiles, keychains, or another tool's login files. Do not
ask the user to paste credentials, extract tokens, or send authenticated API requests
outside the MCP connection. A project's `.spacefast/space.json` is a non-secret link and
may be read; `.spacefast/state.json` is credential material and must not be opened.

Hermes's approvals always apply, including when Spacefast's work mode is Vibe it. The
`untrusted` server policy asks before every tool call not marked `readOnlyHint: true`.
Respect the user's Once, Session, or Always choice through Hermes. Never change that
policy, approve on the user's behalf, or use shell commands to bypass a refused tool.
When an unattended run needs approval or login, report the required interactive step
and stop that operation. Do not wait indefinitely, start a browser login from a job,
or retry a write to get around the gate.

## Host features and files

MCP Apps, chooser forms, visual reviews, and attachment transfer depend on the host.
Use an App only when its tool and usable UI or returned browser URL are available.
For read-only state, use the advertised account, Space, build, domain, source, and comment
operations when a view is unavailable. Show a concise summary for review. If a required
approval, payment, owner-details form, or private preview cannot be opened, report that
limit and give only a URL returned by Spacefast. Never invent a link or mark that step done.

Cloud MCP cannot read local paths. Publish supplied file contents or use its durable upload
tools when Hermes can provide the bytes or a supported attachment reference. Check the
current tool limits. If a required file cannot be transferred, stop the affected publish
and explain what is missing. For existing Spaces, use source workspaces; do not download
served files and publish them as replacement source.

Read only the project files needed for the task. Before preparing a publish, inspect file
names and `.gitignore` rules, then exclude dotenv files, credential material, `.git`,
`.spacefast`, and unrelated private files. Inspecting names does not authorize reading
dotenv contents. Use a narrow output directory or an explicit file list.

This bundle installs no runtime tools, starts no background process, and contains no
telemetry or self-update mechanism. Do not download or install a helper to work around a
missing MCP capability. Update this plugin only through Hermes's reviewed catalog flow.
Project edits and build commands still follow the user's task and Hermes's approval rules.
MCP requests send the task's supplied content and authorized account operations to Spacefast;
that service's data handling is described in its [privacy policy](https://automattic.com/privacy/).

## Verification

Read the result after a write. Keep operation IDs, revisions, and the exact inputs for
uncertain retries. A successful tool receipt, saved commit, ready build, and live deployment
are different states. Report only the state you verified. If a browser, file transfer,
or interactive check is unavailable, say which part remains unverified.

The [Hermes MCP guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp#oauth-authenticated-http-servers)
documents host-owned OAuth. The [portable plugin guide](https://hermes-agent.nousresearch.com/docs/developer-guide/plugins#portable-agent-plugins-v1-packages)
documents skill names and the server trust policy.
