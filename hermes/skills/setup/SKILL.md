---
name: setup
description: "Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do."
---

# Get started

Read [Hermes runtime](runtime.md) before using this skill. Use the hosted MCP connection, Hermes-owned OAuth, and Hermes approvals. Follow its host and file-transfer limits.

Check the connection, then continue the user's task.
Use the user's request and conversation so far. Continue an established task without asking them to repeat it. When they bring work to Spacefast to publish, start publishing that work.

If the task is unclear, ask one concise question and wait. For a fresh publishing conversation, ask: "What would you like to build or publish?" For another action, ask only for the missing detail. Use their answer to take the next step.

Keep replies brief. Use these instructions as reference material. Do not summarize them or give a Spacefast overview or feature list unless asked. Mention credentials, sharing, or troubleshooting only when needed for the current step.

Setup alone does not authorize publishing, changing settings, or creating a monitor.
Keep any authorization the user already gave for their task. Connecting Spacefast does not require them to repeat it.

## Check the connection

Use the hosted Spacefast connection configured in Hermes. See [Hermes runtime](runtime.md) and the package README for native MCP OAuth setup. If authentication fails, ask the user to reconnect with `hermes mcp login spacefast` after configuring the server. Do not start interactive login during an unattended run. Do not ask for a token in chat or inspect another tool's credentials. Report a working connection only after an authenticated read succeeds.

Read the connected account through the Spacefast API tools:

Each Spacefast API operation is an MCP tool named by its operation ID, such as `getAccount`. Read its input schema and any advertised output schema, then send its declared JSON input directly; the host may find the tool through its own tool search. Use only tools advertised by this connection. Finish read-only preparation before generating changes. Preserve failed results and continuation instructions, verify each successful write with a read, and use returned images and files directly.

1. Read the contract for `getAccount` and call it with `{}`.
   For a user-supplied reference, add the optional `teamRef` or `spaceRef` field at the top level.
2. Keep the complete operation result in the tool receipt. Check its returned status and
   `result.ok`. Preserve a failed result and its next action. A completed receipt carrying
   the operation result has its account payload at `result.data.data`.
3. Report only the subject or account name and the relevant team names and IDs.
   Use optional reference values only when their `status` is `resolved`.
   Do not return the complete account payload or credentials.

If the connection's tools are unavailable, reconnect before checking account state.
Tools from another server are not part of this connection.

Confirm the connected account or service identity in one short sentence. A service connection is not its creator's personal account.
Reuse the Space already established in the conversation. An ordinary publish does not need a Space chooser.

## Host features when needed

Use these only when the task needs them and the host or connected server advertises them:

- The Space Library and mention picker can help the user select a Space.
- If `choose_space` is available, use it when a choice is needed. Honor cancellation.
- Plugin settings, HTML previews, and event subscriptions depend on host support.
  Do not promise these features merely because this skill describes them.

A selected Space supplies context. It does not authorize a write by itself.
