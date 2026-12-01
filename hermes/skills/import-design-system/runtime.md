# Hermes runtime

Use the hosted Spacefast MCP connection at `https://mcp.spacefast.com`. Use only the
advertised tools and their current schemas. Operation names in these references may
have a Hermes prefix. Bundled skills are named `spacefast:<skill-name>`; load them with
`skills_list` and `skill_view`.

Hermes owns authentication and token refresh. Connection setup uses a native
`mcp_servers.spacefast` entry with `url: https://mcp.spacefast.com`, `auth: oauth`,
`trust: untrusted`, and `strict_redirect_headers: true`. The user can reconnect with
`hermes mcp login spacefast` and check with `hermes mcp test spacefast`. Ask for interactive
setup when needed; never start login or wait indefinitely in an unattended run.
Do not open credential stores, dotenv files, browser profiles, keychains, or another
tool's login files. Never extract tokens, accept credentials in chat, or send authenticated
API requests outside this MCP connection. Read only a project's non-secret
`.spacefast/space.json` link; never open `.spacefast/state.json`.

Hermes approvals always apply, including Spacefast's Vibe it mode. The `untrusted`
policy asks before tools not marked `readOnlyHint: true`; respect the user's choices
through Hermes. Never change that policy, approve on the user's behalf, or use another
route after refusal. If an unattended run needs approval or login, report the required
interactive step and stop that operation.

MCP Apps, forms, preview UIs, and attachment transfers depend on the host. Use a view only
when its tool and usable UI or returned browser URL are available. For read-only state,
use the advertised account, Space, build, domain, source, or comment operations and show
a concise summary. If a required approval, payment, owner-details form, or private preview
cannot be opened, report the limit and give only a URL actually returned by Spacefast.
Do not invent links or count unavailable visual checks as passed.

Cloud MCP cannot read local paths. Send only the intended file contents or use supported
durable uploads. If required bytes cannot be transferred, stop the affected publish.
Inspect file names and ignore rules before upload; exclude dotenv files, credential
material, `.git`, `.spacefast`, and unrelated private files without reading their contents.
Use source workspaces for existing Spaces instead of copying served files back as source.

This bundle uses no runtime downloads, helper installers, background processes, telemetry,
or self-update mechanism. Do not add one to work around a missing capability. Project
edits and build commands still follow the user's request and Hermes approvals. Plugin
updates use Hermes's reviewed catalog flow. Keep exact revisions and operation IDs,
verify writes by reading, and report source, build, and live states separately.
