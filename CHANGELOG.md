# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.4.2] - 2026-12-29

### Changed

1. `hitechcloud-vdb-mariadb` (0.1.2): links all 33 vDB MariaDB repositories through the index
   https://github.com/hitechcloudvn/vdb-mariadb-ecosystem and a new `references/repositories.md` grouped like
   the index (agents, MariaDB Vector, operations, application examples, workshop, community tools).
2. `catalogue.json` (0.4.2), `llms.txt`, ecosystem catalogue: the remaining vdb-mariadb repositories and the
   index; the 14 community repositories are listed under `vdb_mariadb.community_repositories` (personal
   projects, not HiTechCloud products); AI client plugin releases 0.4.2.

## [0.4.1] - 2026-12-29

### Changed

1. `hitechcloud-vdb-mariadb`: links the vdb-mariadb repositories that now exist (agent-kit,
   vector-rag-vi, migrate, slow-query-advisor) and the org search for the full list.
2. `catalogue.json` (0.4.1), `llms.txt`, ecosystem catalogue: the two new repositories; AI client plugin
   releases 0.4.1.

## [0.4.0] - 2026-12-29

### Added

1. `hitechcloud-vdb-mariadb`: HiTechCloud vDB MariaDB, the managed MariaDB service: MariaDB 11.8 LTS,
   11.4 LTS and 10.11 LTS, MariaDB Vector on 11.8, plans (product_id 3581-3584) and ordering through the
   order form, the official MariaDB AI Plugins (https://ai-plugins.mariadb.org/) and the HiTechCloud
   repositories vdb-mariadb-agent-kit and vdb-mariadb-vector-rag-vi. MariaDB Ecosystem Hub listing is in
   progress.

### Changed

1. `hitechcloud-mcp`: tool groups checked against the live server on 2026-12-29 (461 tools in 13 groups):
   adds the legal, eContract, eInvoice, Helpdesk, Pay Connect, eKYC, Private PKI, Status Page, Email Hybrid
   and notification tools; new Transport section (Streamable HTTP only, no legacy SSE endpoint, `mcp-remote`
   bridge for SSE/stdio-only clients), token and bridge configuration examples, default OAuth scopes.
2. `hitechcloud-ai-clients`: troubleshooting row for clients that only offer SSE or stdio.
3. `hitechcloud-panel`: notes the release current when this version was published (4.3.4); the newest
   version is still read from https://get.panel.hitechcloud.vn/version.
4. `hitechcloud-ecosystem`, `catalogue.json` (0.4.0), `llms.txt`, README: vDB MariaDB section and
   repositories, MCP transport and tool groups, AI client plugin releases 0.4.0.

### Removed

1. `hitechcloud-mcp-admin`: guidance for HiTechCloud staff is no longer part of the public skills.

## [0.3.4] - 2026-12-28

### Changed

1. `hitechcloud-panel`: the "Download mirror" row and host name are gone. HiTechCloud Panel installs and
   updates only from GitHub Releases of https://github.com/hitechcloudvn/hitechcloud-panel-releases
   (`panel-v*`, `cli-v*`); the newest version is at https://get.panel.hitechcloud.vn/version and the
   install command stays `bash <(curl -fsSL https://get.panel.hitechcloud.vn)`.
2. `hitechcloud-panel`: Panel 4.3.4 removes the private-mirror setting; ClamAV
   uses the official signature source by default. Signatures unchanged (Ed25519 `a75d0fef44427f5c`,
   GPG `9A8B5A338EF9F1E58AD25368B005666BC054D302`).
3. `catalogue.json` (0.3.4), `llms.txt`: `mirrors` replaced by `downloads` / `latest_version`; AI client
   plugin releases 0.3.4.

## [0.3.3] - 2026-12-28

### Changed

1. `hitechcloud-panel`: every Panel host name is now under `panel.hitechcloud.vn`: packages
   https://packages.panel.hitechcloud.vn, mirror https://mirrors.panel.hitechcloud.vn, IP lookup
   https://ip.panel.hitechcloud.vn, site and docs https://panel.hitechcloud.vn, installer
   https://get.panel.hitechcloud.vn (Panel 4.3.3 moves servers to these names). No link to the retired
   product domain remains.
2. `hitechcloud-panel`: release tag examples no longer name a version; quote the latest version only from
   the releases list of hitechcloud-panel-releases.
3. `catalogue.json` (0.3.3), `llms.txt`, ecosystem catalogue: the same host names; AI client plugin
   releases 0.3.3.

## [0.3.2] - 2026-12-28

### Changed

1. `hitechcloud-panel`: the previous product domain is retired (product site and docs are
   https://panel.hitechcloud.vn); the old install command is replaced by `bash <(curl -fsSL https://get.panel.hitechcloud.vn)`,
   which verifies the GPG (`9A8B5A338EF9F1E58AD25368B005666BC054D302`) and Ed25519 signatures.
2. `hitechcloud-panel`: new Ed25519 release signing key `a75d0fef44427f5c` from Panel 4.3.2 (the old key
   `e36116ab8dcff9ab` was lost); servers running CLI 4.0.1 to 4.3.1 must re-run the install command once
   to reach 4.3.2 (being released).
3. `hitechcloud-panel`: package repository (el8/el9/el10, Debian bookworm,
   Ubuntu jammy/noble, `index.json`, sample `.repo`/`.list` files, `RPM-GPG-KEY-hitechcloud`).
4. `hitechcloud-ecosystem`, `catalogue.json` (0.3.2) and `llms.txt`: the same Panel facts; AI client plugin
   releases 0.3.2.

## [0.3.1] - 2026-12-27

### Changed

1. `hitechcloud-panel`: official install command `bash <(curl -fsSL https://get.panel.hitechcloud.vn)`
   (the `install.sh` of hitechcloud-panel-releases, which verifies the GPG signature and checksums before
   running `hitechcloudcli server-install`); also in `catalogue.json` (0.3.1), `llms.txt` and the README.

## [0.3.0] - 2026-12-27

### Added

1. `hitechcloud-panel`: HiTechCloud Panel plans (Community free with 3 accounts and 50 domains; Enterprise
   290.000đ/month or 2.900.000đ/year with a 30-day trial; Enterprise NOC 190.000đ/IP/month), ordering
   links on my.hitechcloud.vn, licence activation with `hitechcloudcli license <key>`, and verification of
   the builds in hitechcloudvn/hitechcloud-panel-releases (SHA256SUMS + GPG signature
   `9A8B5A338EF9F1E58AD25368B005666BC054D302`); website and demo links.

### Changed

1. `hitechcloud-terraform`: provider v1.3.1 with GPG-signed releases (`SHA256SUMS.sig`), verification steps.
2. `hitechcloud-user-api`: OTE sandbox section listing the simulated calls (`/details`, `/balance`,
   `/category`, `/order`, `/domain/order`, `/certificate/*`, VM power and suspend).
3. `hitechcloud-mail`: Gmail/Outlook sign-in through HiTechCloud ID, a feature of the HiTechCloud Mail
   app being rolled out gradually.
4. `hitechcloud-ecosystem` and `hitechcloud-cli`: HiTechCloud Panel entries, `hitechcloud` vs `hitechcloudcli`.
5. `catalogue.json` (0.3.0), `llms.txt` and the ecosystem catalogue: Terraform v1.3.1,
   hitechcloud-panel-releases, current plugin and CLI releases (0.3.0).

## [0.2.2] - 2026-12-27

### Changed

1. `hitechcloud-sdk`: User API SDK v2.2.0 adds Kotlin (`vn.hitechcloud:hitechcloud-sdk-kotlin`, GitHub Packages),
   Swift (`HiTechCloudSDK`, SwiftPM from the tag, `Package.swift` at the repository root) and Dart/Flutter
   (`hitechcloud_sdk`, install from git until pub.dev); install table, quick starts and `references/languages.md` updated.
2. The 24 product SDK skills: Kotlin, Swift and Dart rows in the install tables; every product SDK is now 11 languages,
   release v0.2.0 (ai, ai-shield, compute, datacenter, domain, einvoice, registrar, sender) or v0.2.1 (the others).
3. `catalogue.json` (0.2.2), `llms.txt` and the ecosystem catalogue list the new packages (`github-packages-maven`,
   `swiftpm`, `pub`) and the new releases.

## [0.2.1] - 2026-12-27

### Changed

1. `hitechcloud-terraform`: provider v1.3.0 (official Go SDK, 47 resources, 61 data sources, ordering
   resources with money warnings, `ote = true` sandbox, `base_url`, `max_retries`); catalogue and llms.txt updated.

## [0.2.0] - 2026-12-27

### Added

1. `hitechcloud-ecosystem`: map of every API, SDK, plugin and package, plus `catalogue.json` (machine-readable:
   repositories, packages, registry status, base URLs, skills) and `llms.txt` at the repository root.
2. 24 product SDK skills `hitechcloud-<product>-sdk` (compute, gpu, storage, network, datacenter, domain,
   hosting-email, software-licenses, managed-services, managed-dns, registrar, rdap, sender, payconnect,
   einvoice, ekyc, id, pki, pdp, legaldocs, licensing, status-page, ai, ai-shield), each with install per
   language (registry status checked), authentication, examples and an endpoint reference.
3. SDK skills `hitechcloud-crm-sdk`, `hitechcloud-omnichannel-sdk`, `hitechcloud-sale-ai-sdk`, `hitechcloud-vneid-sdk`,
   `hitechcloud-waf-sdk`, `hitechcloud-tools-sdk`, `hitechpos-sdk`, `vietqr-core-sdk`.
4. Framework skills `hitechcloud-laravel` (24 packages + laravel-core), `hitechcloud-rust-core`, `hitechcloud-go-core`,
   `hitechcloud-webhooks`.
5. `hitechcloud-reseller`: WHMCS, HostBill, FOSSBilling, Paymenter, Blesta, ClientExec and BILLmanager modules and
   the `hitechcloud/reseller` engine, with honest limits per platform.
6. `hitechcloud-terraform`, `hitechcloud-mail`, `hitechcloud-ai-clients`, and `hitechcloud-mcp-admin` (staff-only
   rules, no internal addresses).

### Changed

1. `hitechcloud-sdk`: v2.1.0, verified install commands per language, corrected package names.
2. `hitechcloud-cli`: Homebrew tap `hitechcloudvn/tap/hitechcloud-cli`, `mcp install` for 19 clients.
3. Repository checks validate `catalogue.json` and `llms.txt`.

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

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.3.4...HEAD
[0.3.4]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.3.3...v0.3.4
[0.3.3]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.2...v0.2.0
[0.1.2]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/hitechcloudvn/hitechcloud-skills/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-skills/releases/tag/v0.1.0
