# Spacefast for Hermes

![Spacefast](assets/logo.png)

Build and publish websites, apps, reports, and other artifacts with Spacefast.
Keep working on the same Space through chat: edit its source, check deployments,
manage sharing, connect a domain, or apply your team's design system.

This package includes 13 task skills and one hosted MCP connection. It uses
Hermes' portable Agent Plugins v1 support. It has no Python entrypoint, Desktop
JavaScript, lifecycle hooks, bundled executables, or Python dependencies.

## Install

This directory is the Hermes catalog distribution. While the catalog submission
is under review, install this directory from a checkout with:

```bash
hermes plugins install ./hermes --no-enable
hermes plugins enable spacefast
```

Use Hermes 0.23.5 or newer. Once the catalog entry is accepted, you can install it
with `hermes plugins install spacefast`. Catalog installs use the exact commit
reviewed by the Hermes maintainers.

## Connect your account

The hosted service requires a Spacefast account and OAuth sign-in. Hermes owns
the authorization flow and token storage. No API key belongs in this package.

Portable `mcp.json` does not have an OAuth field. Add this server to your active
Hermes profile through its MCP settings, or merge this block into that profile's
`config.yaml` without replacing your other settings:

```yaml
mcp_servers:
  spacefast:
    url: https://mcp.spacefast.com
    auth: oauth
    trust: untrusted
    strict_redirect_headers: true
```

The native entry takes precedence over the package's server of the same name.
Keep `trust: untrusted` so Hermes asks before write-capable tool calls. Then run:

```bash
hermes mcp login spacefast
```

Complete the browser sign-in, then restart or reload MCP through Hermes. Do this
interactively. If sign-in or an approval is needed during an unattended run, the
task must stop and report it instead of opening a browser or waiting indefinitely.

## Use

Ask Hermes: **Publish this project with Spacefast.**

The skills cover publishing, building a website, editing an existing Space,
sharing, custom domains, deployment recovery, design systems, and Show & Tell.
The moderation skill requires an authorized Spacefast moderator account.
Hermes exposes the skills as `spacefast:<skill-name>`.

This distribution uses the hosted MCP tools. It does not install or sign in to
the Spacefast CLI, transfer credentials to another client, or publish anonymously.
File uploads must fit the connected tool's supported transfer methods and limits.
If the host cannot transfer a file or show a required form, the agent reports the
limitation. It does not switch to a credential file or direct API workaround.

Spacefast's account features and limits depend on your plan. Domain registration
and other paid actions can cost money and require your explicit request and the
host's approval. Installing this plugin does not buy anything.

## Data and permissions

- Network calls go to `https://mcp.spacefast.com` for the work you request.
  Hermes also contacts the OAuth endpoints advertised by Spacefast when you sign
  in. Returned preview, asset, build, and sign-in links may be opened as needed
  for that task. Publishing sends your selected files and content to Spacefast.
- The agent can read and edit the project files you ask it to work on, including
  the non-secret `.spacefast/space.json` link metadata. Building and checking your
  project may run its normal shell commands through Hermes' approval system.
  Secrets, dotenv contents, `.spacefast/state.json`, and credential stores must
  never be read, printed, committed, or included in an upload by this plugin.
- Hermes stores and refreshes OAuth credentials. The package contains no
  credentials and never reads Hermes' auth files, browser profiles, keychains,
  or another program's saved login.
- The plugin starts no background processes and has no telemetry or usage
  reporting. The hosted service processes requested content and operational
  account data under its privacy policy. The Spacefast CLI's telemetry is not
  involved because this distribution does not use the CLI.
- The package requests `untrusted` MCP access. Hermes controls approvals;
  Spacefast's work-mode instructions do not override them. The plugin never
  enables YOLO mode or changes approval settings.
- The plugin has no self-updater. Updates come through a reviewed catalog SHA
  change and `hermes plugins update spacefast`.

Content and account data may remain for more than 30 days. Deleting a Space takes
it offline; its content remains until Spacefast purges it. Published content is
accessible according to the Space's access settings. Follow the user's requested
access level and verify it after a change.

Spacefast is developed by Automattic Inc. See the
[privacy policy](https://automattic.com/privacy/),
[terms](https://wordpress.com/tos/), and
[support page](https://automattic.com/contact/).

## Source

This directory is based on the Spacefast 0.10.0 plugin skills, with hosted-MCP
routing and Hermes approval guidance. The other client distributions remain
separate. See [Hermes usage guidance](USAGE.md) and the
[Spacefast agent guide](https://spacefast.com/docs/agents).
