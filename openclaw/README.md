# Spacefast for OpenClaw

Build and publish websites, apps, reports, and other artifacts with Spacefast.
This native OpenClaw plugin includes 13 task skills and the hosted Spacefast MCP
connection. It requires OpenClaw 2026.11.13 or newer.

## Install

Download the OpenClaw ZIP from this repository and install it:

```bash
openclaw plugins install ./spacefast-clawhub-0.10.0.zip
openclaw plugins enable spacefast
```

With the Gateway running, open the plugin's **Accounts** section and sign in to
Spacefast. You can also start the same sign-in from the terminal:

```bash
openclaw mcp login spacefast
```

The hosted MCP connection requires OAuth. OpenClaw owns the sign-in and saved
credentials. The plugin does not bundle credentials or create a second credential
store. A same-name server in your OpenClaw settings overrides the plugin's server
declaration; check that configuration if the connection does not appear.

Ask your agent: **Publish this project with Spacefast.**

## Included

- Build, publish, and edit Spaces.
- Check deployments and recover a failed deployment.
- Manage sharing and custom domains.
- Read and apply team design standards.
- Import, update, and verify design systems.
- Submit or moderate Show & Tell when the account has the required permissions.

The plugin declares its skill directory and HTTPS MCP server in
`openclaw.plugin.json`. Its JavaScript entrypoint registers no hooks, tools, or
background jobs. Tools are discovered from the hosted server after sign-in.
OpenClaw and Spacefast retain their own approval and access controls.

## Data handling

Spacefast is developed by Automattic Inc. The MCP connection sends the content
and account data needed for your requested task to `https://mcp.spacefast.com`.
Spacefast reads and stores the files, source code, and other content you choose
to publish or manage. This can include personal data. Account and team features
also use profile information such as names and email addresses.

The skills can read and edit the project you ask the agent to work on, run its
build commands, and read `.spacefast/space.json` for non-secret project links.
They must not print or publish credentials, dotenv files, or
`.spacefast/state.json`. Published content follows the Space's access settings.
Content and account data can remain longer than 30 days. Deleting a Space takes
it offline; its content remains until Spacefast purges it.

The optional Spacefast CLI is separate from this plugin. Use it only within the
skill's setup and authorization rules. It sends API requests and uploads to
`https://api.spacefast.com` and API-returned upload destinations. CLI install and
setup telemetry records the agent, method, outcome, reason code, CLI version,
OS, and timestamp. Set `SPACEFAST_TELEMETRY_DISABLED=1` or `DO_NOT_TRACK=1` to
disable it before use. Plugin code and hooks send no telemetry.

[Privacy](https://automattic.com/privacy/) ·
[Terms](https://wordpress.com/tos/) ·
[Support](https://automattic.com/contact/)

## Package for ClawHub

From the repository root:

```bash
python3 scripts/package-openclaw.py
npx --yes clawhub@0.27.0 package validate ./openclaw
npx --yes clawhub@0.27.0 package publish ./openclaw --dry-run
```

Upload the generated `spacefast-clawhub-0.10.0.zip` on ClawHub's **Publish Plugin**
page as a **code-plugin**. Its root includes `openclaw.plugin.json`,
`package.json`, and the declared JavaScript entrypoint. Do not upload the general
multi-client archive or the older Claude-format ClawHub archive.

Use `spacefast/plugins` as the source repository, `openclaw` as the source path,
and the full commit SHA containing this directory as the source commit.

## Guides

- [Spacefast agent guide](https://spacefast.com/docs/agents)
- [OpenClaw plugin installation](https://docs.openclaw.ai/cli/plugins/install)
- [OpenClaw MCP authentication](https://docs.openclaw.ai/tools/mcp)
