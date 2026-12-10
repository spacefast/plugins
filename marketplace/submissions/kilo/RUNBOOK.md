# Kilo marketplace submission

Status: **Blocked by hard-gate prerequisites**  
Customer-facing availability: **Not listed**  
Verified: **2026-08-27**

## Hard-gate blockers

- `published_setup_ui`
- `downstream_setup_ui_pins`
- `openai_app_registration`
- `live_openai_challenge`
- `reviewer_account`
- `submission_day_reverification`

## Submit

- Door: https://github.com/Kilo-Org/kilo-marketplace/compare
- Mechanism: pull_request
- Source: https://github.com/Kilo-Org/kilo-marketplace
- Source commit: `2175562d3d2bb7796184e0e5d14a3007d413e971`
- Public plugin commit: `{{PLUGINS_SHA}}`
- Slug: `spacefast` (final; do not rename)
- Privacy: https://automattic.com/privacy/
- Terms: https://automattic.com/tos/
- Support: https://my.spacefast.com/feedback
- Reviewer account pointer: GitHub marketplace-reviewers environment: SPACEFAST_REVIEWER_ACCOUNT

## Upload or paste

- `marketplace/submissions/kilo/entry.json`
- `marketplace/submissions/kilo/mcps/spacefast/MCP.yaml`
- `marketplace/submissions/kilo/skills/spacefast/SKILL.md`
- `marketplace/submissions/kilo/skills/spacefast/references.md`
- `marketplace/submissions/kilo/skills/spacefast/agents/openai.yaml`
- `plugins/assets/logo.png`
- `plugins/assets/logo-400.png`
- `plugins/assets/logo.svg`

## Final upstream check

Copy the generated `mcps/spacefast/MCP.yaml` and the complete `skills/spacefast` directory, including its references and metadata, then run the upstream marketplace checks before opening one PR.

The store copy, commands, URLs, keywords, and asset paths in these files are generated. Do not edit them by hand. The plugin sends no hook telemetry. CLI setup telemetry is disclosed before use and can be disabled with `SPACEFAST_TELEMETRY_DISABLED=1 or DO_NOT_TRACK=1`.
