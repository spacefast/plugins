# Spacefast for Claude Code (On-Device stdio MCP)

Build, publish, and manage Spacefast spaces from Claude Code using On-Device MCP. This plugin adds 12 task skills, setup, and one local stdio MCP connection running `npx -y spacefast mcp`.

## Install

```sh
claude plugin marketplace add spacefast/plugins
claude plugin install spacefast-code@spacefast
```

Start a new Claude Code session so the plugin loads.

## Use

Ask Claude Code: **Publish this project with Spacefast.** The matching skill handles building,
publishing, editing, sharing, domains, or deployment recovery.

Runs On-Device MCP locally over stdio so Claude Code uses local CLI sign-in, connected services, and inline publishing through MCP. The native `sf` build on macOS and Linux supports `publish` with a workspace-relative `path` or the current workspace. With `npx` or Windows, send inline `files` or use the CLI.

## Included

- Publish files and folders, then update the same space
- Edit Space source files through MCP without a local checkout
- Inspect deployments, domains, and analytics
- Handle anonymous claim actions and account tokens safely
- Choose direct publish or hosted MCP for the job
- Local stdio MCP (`npx -y spacefast mcp`) with local CLI sign-in

## Publish to your team

Sign in to Spacefast in the browser window that opens the first time an account tool runs.

## Linked projects and design verification

The skills read `.spacefast/space.json` when working with a linked project and preserve its existing
Space link. Treat `.spacefast/state.json` as credential material: never print, commit, or archive it.

The publishing skills require `verify-design-system` before deploying changed work through MCP
or the CLI, including builds and promotion. Follow the user's existing task and approval requirements.

The Claude plugin includes no lifecycle hooks. These checks rely on the skill instructions.

## Data handling

Spacefast is developed by Automattic Inc. This plugin starts the Spacefast CLI locally as an
On-Device stdio MCP server (`npx -y spacefast mcp`). The local server sends API requests to
`https://api.spacefast.com` and uploads the files or content you choose to publish to the
destinations returned by that API. Account and team features use profile information such as names
and email addresses. Sign-in uses local CLI login (or a configured API key); credentials stay on
your machine and are not bundled with the plugin.

Published content is served according to the Space's access settings. Content and account data can
remain longer than 30 days. Deleting a Space takes it offline; its content remains until Spacefast
purges it. CLI install and setup telemetry goes to `https://api.spacefast.com/v1/events` and has
the separate retention periods and opt-outs below.

See the [privacy policy](https://automattic.com/privacy/), [terms of service](https://automattic.com/tos/),
and [support page](https://my.spacefast.com/feedback).

## Telemetry

The CLI records only install and setup outcomes: agent, method,
outcome, reason code, CLI version, OS, and timestamp. It never sends a machine, user, team, path,
file-content, or credential identifier. Set `SPACEFAST_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1`
to disable disclosure and delivery before any event is sent.

Raw events are retained for 30 days and aggregate counts for 90 days. See the [privacy policy](https://automattic.com/privacy/).

## Guides

- [Spacefast agent guide](https://spacefast.com/docs/agents)
- [Claude Code plugin installation](https://code.claude.com/docs/en/discover-plugins)
- [Spacefast CLI reference](https://spacefast.com/docs/cli)
