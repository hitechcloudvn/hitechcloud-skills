# HiTechCloud plugin for Claude Code

Connects Claude Code to your HiTechCloud account through the customer MCP server
`https://mcp.hitechcloud.vn/mcp` (OAuth 2.1) and adds slash commands, a read-only review agent and
Agent Skills for services, DNS, domains, invoices, support tickets, the User API, AI Hub, the CLI and SDKs.

Install:

```text
/plugin marketplace add hitechcloudvn/hitechcloud-skills
/plugin install hitechcloud@hitechcloud
```

Then run `/mcp`, select `hitechcloud` and choose **Authenticate** to sign in with HiTechCloud ID.

Commands: `/hitechcloud:services`, `/hitechcloud:dns`, `/hitechcloud:domain-check`,
`/hitechcloud:invoices`, `/hitechcloud:ticket`. Paid, destructive and secret-revealing actions always
need your explicit approval. Full documentation: https://developers.hitechcloud.vn/claude-plugin and the
[repository README](https://github.com/hitechcloudvn/hitechcloud-skills#readme).

Kết nối Claude Code với tài khoản HiTechCloud qua MCP khách hàng (OAuth), kèm lệnh, agent chỉ đọc và
skill. Thao tác tốn tiền, phá huỷ hoặc lộ bí mật luôn cần bạn đồng ý.
