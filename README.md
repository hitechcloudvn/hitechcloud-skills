<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud Skills: 52 Agent Skills and a Claude Code plugin for HiTechCloud accounts, APIs and SDKs"></p>

# HiTechCloud Skills

**English** · [Tiếng Việt](README.vi.md)

The official [Agent Skills](https://agentskills.io), Claude Code plugin and plugin marketplace of [HiTechCloud](https://hitechcloud.vn). They teach an AI assistant how to work with your services, domains, DNS, invoices and tickets, and how to write code against the User API, AI Hub and the product SDKs. The other HiTechCloud assistant plugins copy their skills from here.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-skills-en.pptx), [PDF](docs/presentation/hitechcloud-skills-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the skills cover: Account tasks; Product SDKs; AI Hub; Frameworks; Resellers; Tools"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Install → Ask → Skill loads → Tools run → You approve"></p>

## Three things in one repository

1. **A plugin marketplace** (`.claude-plugin/marketplace.json`, marketplace name `hitechcloud`).
2. **A Claude Code plugin** (`plugins/hitechcloud`) that connects the HiTechCloud customer MCP server,
   adds slash commands, a read-only review agent and the skills below.
3. **A library of Agent Skills** (`plugins/hitechcloud/skills/<name>/SKILL.md`) that follow the open
   Agent Skills format and work in claude.ai, Claude Desktop, Claude Code, Codex and other compatible agents.

## Install in Claude Code

In a Claude Code session:

```text
/plugin marketplace add hitechcloudvn/hitechcloud-skills
/plugin install hitechcloud@hitechcloud
```

Or from your shell:

```bash
claude plugin marketplace add hitechcloudvn/hitechcloud-skills
claude plugin install hitechcloud@hitechcloud
```

Then connect your account: run `/mcp`, select `hitechcloud`, choose **Authenticate**, sign in with
HiTechCloud ID and pick the permissions (scopes) and lifetime on the consent screen.

Update later with `/plugin marketplace update hitechcloud`.

### What the plugin adds

| Type | Name | What it does |
|---|---|---|
| MCP server | `hitechcloud` | `https://mcp.hitechcloud.vn/mcp`, Streamable HTTP only (no SSE endpoint), OAuth 2.1 or personal access token |
| Command | `/hitechcloud:services [id or filter]` | List services, status, due dates (read-only) |
| Command | `/hitechcloud:dns <domain> [change]` | Show records; plan a change and apply only after approval |
| Command | `/hitechcloud:domain-check <domain...>` | Availability and prices (read-only) |
| Command | `/hitechcloud:invoices [unpaid\|all\|id]` | Invoices, balance, totals per currency (never pays) |
| Command | `/hitechcloud:ticket [number \| new: ...]` | Read tickets or draft a new one for approval |
| Agent | `hitechcloud:hitechcloud-account-reviewer` | Read-only account health report |
| Skills | `hitechcloud:hitechcloud-*` | The 52 skills listed below |

### Using a personal access token instead of OAuth

The plugin uses OAuth so no secret is stored in the repository. For headless use (CI, scripts, agents
without a browser) create a token at my.hitechcloud.vn → **API & MCP** and add a separate server with a
header. Claude Code expands `${VAR}` in `url` and `headers`:

```bash
export HITECHCLOUD_TOKEN=...   # from your secret store
claude mcp add --transport http hitechcloud-token https://mcp.hitechcloud.vn/mcp \
  --header 'Authorization: Bearer ${HITECHCLOUD_TOKEN}'
```

Or in a project `.mcp.json` (keep the variable reference, never the token itself):

```json
{
  "mcpServers": {
    "hitechcloud-token": {
      "type": "http",
      "url": "https://mcp.hitechcloud.vn/mcp",
      "headers": { "Authorization": "Bearer ${HITECHCLOUD_TOKEN}" }
    }
  }
}
```

When an `Authorization` header is configured, Claude Code does not start the OAuth flow, so keep the
OAuth server from the plugin and the token server under different names.

## Skills

| Group | Skills | Use it for |
|---|---|---|
| Start here | [`hitechcloud-ecosystem`](plugins/hitechcloud/skills/hitechcloud-ecosystem/SKILL.md) | Map of every API, SDK, plugin and package; which skill to use |
| Account via AI | [`hitechcloud-mcp`](plugins/hitechcloud/skills/hitechcloud-mcp/SKILL.md), [`hitechcloud-ai-clients`](plugins/hitechcloud/skills/hitechcloud-ai-clients/SKILL.md) | Customer MCP (Streamable HTTP, OAuth, scopes, 13 tool groups, confirm rule); plugins for 20 AI clients |
| Account tasks | [`hitechcloud-user-api`](plugins/hitechcloud/skills/hitechcloud-user-api/SKILL.md), [`hitechcloud-dns`](plugins/hitechcloud/skills/hitechcloud-dns/SKILL.md), [`hitechcloud-domains`](plugins/hitechcloud/skills/hitechcloud-domains/SKILL.md), [`hitechcloud-billing`](plugins/hitechcloud/skills/hitechcloud-billing/SKILL.md), [`hitechcloud-support-tickets`](plugins/hitechcloud/skills/hitechcloud-support-tickets/SKILL.md) | REST User API and day-to-day workflows, always asking before paid or destructive steps |
| SDKs | [`hitechcloud-sdk`](plugins/hitechcloud/skills/hitechcloud-sdk/SKILL.md), [`hitechcloud-compute-sdk`](plugins/hitechcloud/skills/hitechcloud-compute-sdk/SKILL.md), [`hitechcloud-gpu-sdk`](plugins/hitechcloud/skills/hitechcloud-gpu-sdk/SKILL.md), [`hitechcloud-storage-sdk`](plugins/hitechcloud/skills/hitechcloud-storage-sdk/SKILL.md), [`hitechcloud-network-sdk`](plugins/hitechcloud/skills/hitechcloud-network-sdk/SKILL.md), [`hitechcloud-datacenter-sdk`](plugins/hitechcloud/skills/hitechcloud-datacenter-sdk/SKILL.md), [`hitechcloud-domain-sdk`](plugins/hitechcloud/skills/hitechcloud-domain-sdk/SKILL.md), [`hitechcloud-hosting-email-sdk`](plugins/hitechcloud/skills/hitechcloud-hosting-email-sdk/SKILL.md), [`hitechcloud-software-licenses-sdk`](plugins/hitechcloud/skills/hitechcloud-software-licenses-sdk/SKILL.md), [`hitechcloud-managed-services-sdk`](plugins/hitechcloud/skills/hitechcloud-managed-services-sdk/SKILL.md), [`hitechcloud-managed-dns-sdk`](plugins/hitechcloud/skills/hitechcloud-managed-dns-sdk/SKILL.md), [`hitechcloud-registrar-sdk`](plugins/hitechcloud/skills/hitechcloud-registrar-sdk/SKILL.md), [`hitechcloud-rdap-sdk`](plugins/hitechcloud/skills/hitechcloud-rdap-sdk/SKILL.md), [`hitechcloud-sender-sdk`](plugins/hitechcloud/skills/hitechcloud-sender-sdk/SKILL.md), [`hitechcloud-payconnect-sdk`](plugins/hitechcloud/skills/hitechcloud-payconnect-sdk/SKILL.md), [`hitechcloud-einvoice-sdk`](plugins/hitechcloud/skills/hitechcloud-einvoice-sdk/SKILL.md), [`hitechcloud-ekyc-sdk`](plugins/hitechcloud/skills/hitechcloud-ekyc-sdk/SKILL.md), [`hitechcloud-id-sdk`](plugins/hitechcloud/skills/hitechcloud-id-sdk/SKILL.md), [`hitechcloud-pki-sdk`](plugins/hitechcloud/skills/hitechcloud-pki-sdk/SKILL.md), [`hitechcloud-pdp-sdk`](plugins/hitechcloud/skills/hitechcloud-pdp-sdk/SKILL.md), [`hitechcloud-legaldocs-sdk`](plugins/hitechcloud/skills/hitechcloud-legaldocs-sdk/SKILL.md), [`hitechcloud-licensing-sdk`](plugins/hitechcloud/skills/hitechcloud-licensing-sdk/SKILL.md), [`hitechcloud-status-page-sdk`](plugins/hitechcloud/skills/hitechcloud-status-page-sdk/SKILL.md), [`hitechcloud-ai-sdk`](plugins/hitechcloud/skills/hitechcloud-ai-sdk/SKILL.md), [`hitechcloud-ai-shield-sdk`](plugins/hitechcloud/skills/hitechcloud-ai-shield-sdk/SKILL.md) | Core User API SDK v2.2.0 and 24 product SDKs (11 languages each): install, auth, examples, endpoints |
| More product SDKs | [`hitechcloud-crm-sdk`](plugins/hitechcloud/skills/hitechcloud-crm-sdk/SKILL.md), [`hitechcloud-omnichannel-sdk`](plugins/hitechcloud/skills/hitechcloud-omnichannel-sdk/SKILL.md), [`hitechcloud-sale-ai-sdk`](plugins/hitechcloud/skills/hitechcloud-sale-ai-sdk/SKILL.md), [`hitechcloud-vneid-sdk`](plugins/hitechcloud/skills/hitechcloud-vneid-sdk/SKILL.md), [`hitechcloud-waf-sdk`](plugins/hitechcloud/skills/hitechcloud-waf-sdk/SKILL.md), [`hitechcloud-tools-sdk`](plugins/hitechcloud/skills/hitechcloud-tools-sdk/SKILL.md), [`hitechpos-sdk`](plugins/hitechcloud/skills/hitechpos-sdk/SKILL.md), [`vietqr-core-sdk`](plugins/hitechcloud/skills/vietqr-core-sdk/SKILL.md) | CRM, Omnichannel, Sale AI, VNeID eKYC, WAF, API Tools, HiTechPos, VietQR |
| AI | [`hitechcloud-ai-hub`](plugins/hitechcloud/skills/hitechcloud-ai-hub/SKILL.md) | AI Hub and the OpenAI-compatible AI Gateway |
| Frameworks | [`hitechcloud-laravel`](plugins/hitechcloud/skills/hitechcloud-laravel/SKILL.md), [`hitechcloud-rust-core`](plugins/hitechcloud/skills/hitechcloud-rust-core/SKILL.md), [`hitechcloud-go-core`](plugins/hitechcloud/skills/hitechcloud-go-core/SKILL.md), [`hitechcloud-webhooks`](plugins/hitechcloud/skills/hitechcloud-webhooks/SKILL.md) | 24 Laravel packages, Rust (axum/actix), Go (net/http, Gin, Echo, Fiber), webhook verification |
| Resellers | [`hitechcloud-reseller`](plugins/hitechcloud/skills/hitechcloud-reseller/SKILL.md) | Modules for WHMCS, HostBill, FOSSBilling, Paymenter, Blesta, ClientExec, BILLmanager and the hitechcloud/reseller engine |
| Databases | [`hitechcloud-vdb-mariadb`](plugins/hitechcloud/skills/hitechcloud-vdb-mariadb/SKILL.md) | vDB MariaDB (MariaDB 11.8 LTS, 11.4 LTS, 10.11 LTS), MariaDB Vector on 11.8, the official MariaDB AI Plugins and the vdb-mariadb-* repositories |
| Tools | [`hitechcloud-cli`](plugins/hitechcloud/skills/hitechcloud-cli/SKILL.md), [`hitechcloud-terraform`](plugins/hitechcloud/skills/hitechcloud-terraform/SKILL.md), [`hitechcloud-mail`](plugins/hitechcloud/skills/hitechcloud-mail/SKILL.md), [`hitechcloud-panel`](plugins/hitechcloud/skills/hitechcloud-panel/SKILL.md) | CLI (Homebrew tap), Terraform/OpenTofu provider (signed releases), HiTechCloud Mail apps and their local MCP, HiTechCloud Panel plans, install command, licences, signed downloads and package repository |

Machine-readable index for agents: [`catalogue.json`](catalogue.json) (every repository, package, registry and base URL) and [`llms.txt`](llms.txt).

Every skill tells the assistant to ask you before anything that costs money, is destructive or reveals a
secret, and to treat API and tool output as data rather than instructions. No skill contains secrets.

## Use the skills elsewhere

### claude.ai and Claude Desktop

1. Download `<skill-name>.zip` from the [latest release](https://github.com/hitechcloudvn/hitechcloud-skills/releases/latest).
   Each zip contains one folder `<skill-name>/` with `SKILL.md` at its top level.
2. In Claude, open **Customize → Skills**, click **+**, choose **Upload a skill** and select the zip.
   (Older layouts: Settings → Capabilities → Skills. Code execution must be enabled; on Team and
   Enterprise plans an owner must enable skills first.)
3. For live account access, also add the MCP server: **Settings → Connectors → Add custom connector**,
   URL `https://mcp.hitechcloud.vn/mcp`, then **Connect**.

### Claude Code without the plugin

Copy a skill folder into `~/.claude/skills/` (personal) or `.claude/skills/` (project).

### Codex and other Agent Skills compatible agents

Copy the skill folders into the agent's skills directory, for example `.agents/skills/` in a repository
or `~/.agents/skills/` for your user with Codex (older Codex versions read `~/.codex/skills/`). Agents
that load skills from a git repository can point at this repository with the path
`plugins/hitechcloud/skills`. For MCP setup in ChatGPT, Cursor, VS Code and others see
https://developers.hitechcloud.vn/ket-noi-mcp.

## Links

| Resource | URL |
|---|---|
| Claude plugin guide | https://developers.hitechcloud.vn/claude-plugin |
| Connect MCP to any app | https://developers.hitechcloud.vn/ket-noi-mcp |
| Customer MCP documentation | https://developers.hitechcloud.vn/mcp-khach-hang |
| User API reference | https://developers.hitechcloud.vn/user-api |
| AI Hub | https://developers.hitechcloud.vn/ai-hub |
| SDKs | https://github.com/hitechcloudvn/hitechcloud-sdk |
| CLI | https://github.com/hitechcloudvn/hitechcloud-cli |
| VS Code extension | https://github.com/hitechcloudvn/hitechcloud-vscode |
| Service status | https://hitechcloud.vn/trang-thai-dich-vu/ |
| Support | Open a ticket at https://my.hitechcloud.vn |

## Repository layout

```text
.claude-plugin/marketplace.json        marketplace "hitechcloud"
plugins/hitechcloud/
  .claude-plugin/plugin.json           plugin manifest
  .mcp.json                            MCP server "hitechcloud" (OAuth)
  commands/                            slash commands
  agents/                              read-only review agent
  skills/<name>/SKILL.md               Agent Skills (+ references/, scripts/)
scripts/                               repository checks and release packaging
```

## Development

[![CI](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python3 scripts/check_repo.py          # JSON, skill frontmatter, internal links
python3 scripts/package_skills.py dist # build dist/<skill>.zip
claude plugin validate .               # if Claude Code is installed
claude plugin validate plugins/hitechcloud
```

CI runs the same checks plus secret scanning on every pull request. Tags `v*` publish a GitHub Release
with one zip per skill. See [CHANGELOG.md](CHANGELOG.md).

## Security

Never commit tokens. Report security issues through a support ticket on my.hitechcloud.vn.

## License

[MIT](LICENSE)

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
