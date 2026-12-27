# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.2] - 2026-12-27

### Fixed

- User API base URLs now include `/api` (`https://api.hitechcloud.vn/api`, `https://ote.hitechcloud.vn/api`)
  in `hitechcloud_api.py` and the user-api, cli and sdk skills; `legacy` / `my` alias production.
- Removed the temporary "use `https://my.hitechcloud.vn/api`" notes: api/ote are live and
  `my.hitechcloud.vn/api` redirects (308) for external callers.

## [0.1.1] - 2026-12-27

### Changed

1. Skill `hitechcloud-ai-hub`: the model API now lives at `https://ai-hub.hitechcloud.vn/gateway/v1`
   (also Anthropic Messages `/gateway/v1/messages`, Gemini `/gateway/v1beta`, model MCP
   `/gateway/mcp`); the old `ai-mcpgw.hitechcloud.vn` host is retired. Removed the "rolling out" status.

## [0.1.0] - 2026-12-27

### Added

1. Plugin marketplace `hitechcloud` with the plugin `hitechcloud`.
2. Plugin: customer MCP server `hitechcloud` (`https://mcp.hitechcloud.vn/mcp`, OAuth), commands
   `services`, `dns`, `domain-check`, `invoices`, `ticket`, and the read-only agent
   `hitechcloud-account-reviewer`.
3. Agent Skills: `hitechcloud-user-api` (with a standard-library Python client), `hitechcloud-mcp`,
   `hitechcloud-dns`, `hitechcloud-domains`, `hitechcloud-billing`, `hitechcloud-support-tickets`,
   `hitechcloud-ai-hub`, `hitechcloud-cli`, `hitechcloud-sdk`.
4. CI: JSON and skill frontmatter checks, internal link check, Python lint, secret scanning, and
   `claude plugin validate`. Release workflow that attaches one zip per skill.

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.2...HEAD
[0.1.2]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-skills/releases/tag/v0.1.0
