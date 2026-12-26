# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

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

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-skills/releases/tag/v0.1.0
