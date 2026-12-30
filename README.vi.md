<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud Skills: 52 Agent Skill và plugin Claude Code cho tài khoản, API và SDK HiTechCloud"></p>

# HiTechCloud Skills

[English](README.md) · **Tiếng Việt**

Bộ [Agent Skills](https://agentskills.io), plugin Claude Code và marketplace plugin chính thức của [HiTechCloud](https://hitechcloud.vn). Bộ skill chỉ cho trợ lý AI cách làm việc với dịch vụ, tên miền, DNS, hoá đơn, phiếu hỗ trợ của bạn, và cách viết mã với User API, AI Hub cùng SDK từng sản phẩm. Các plugin trợ lý khác của HiTechCloud chép skill từ đây.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-skills-vi.pptx), [PDF](docs/presentation/hitechcloud-skills-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Bộ skill nói về những gì: Việc tài khoản; SDK sản phẩm; AI Hub; Framework; Đại lý; Công cụ"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Cài đặt → Nêu việc → Nạp skill → Chạy công cụ → Bạn duyệt"></p>

## Ba thứ trong một repo

1. **Marketplace plugin** (`.claude-plugin/marketplace.json`, tên marketplace `hitechcloud`).
2. **Plugin Claude Code** (`plugins/hitechcloud`): kết nối MCP khách hàng của HiTechCloud, thêm lệnh
   gạch chéo, một agent rà soát chỉ đọc và các skill bên dưới.
3. **Thư viện Agent Skills** (`plugins/hitechcloud/skills/<tên>/SKILL.md`) theo chuẩn mở Agent Skills,
   dùng được trên claude.ai, Claude Desktop, Claude Code, Codex và các agent tương thích.

## Cài trong Claude Code

Trong phiên Claude Code:

```text
/plugin marketplace add hitechcloudvn/hitechcloud-skills
/plugin install hitechcloud@hitechcloud
```

Hoặc từ terminal:

```bash
claude plugin marketplace add hitechcloudvn/hitechcloud-skills
claude plugin install hitechcloud@hitechcloud
```

Sau đó kết nối tài khoản: chạy `/mcp`, chọn `hitechcloud`, bấm **Authenticate**, đăng nhập HiTechCloud ID
và chọn quyền (phạm vi) cùng thời hạn trên màn hình đồng ý.

Cập nhật về sau: `/plugin marketplace update hitechcloud`.

### Plugin thêm những gì

| Loại | Tên | Chức năng |
|---|---|---|
| MCP server | `hitechcloud` | `https://mcp.hitechcloud.vn/mcp`, chỉ Streamable HTTP (không có endpoint SSE), OAuth 2.1 hoặc token cá nhân |
| Lệnh | `/hitechcloud:services [mã hoặc từ lọc]` | Danh sách dịch vụ, trạng thái, hạn (chỉ đọc) |
| Lệnh | `/hitechcloud:dns <tên miền> [thay đổi]` | Xem bản ghi; lập kế hoạch thay đổi, chỉ áp dụng khi bạn duyệt |
| Lệnh | `/hitechcloud:domain-check <tên miền...>` | Còn trống không và giá (chỉ đọc) |
| Lệnh | `/hitechcloud:invoices [unpaid\|all\|mã]` | Hoá đơn, số dư, tổng theo đơn vị tiền (không thanh toán) |
| Lệnh | `/hitechcloud:ticket [số phiếu \| new: ...]` | Đọc phiếu hoặc soạn phiếu mới để bạn duyệt |
| Agent | `hitechcloud:hitechcloud-account-reviewer` | Báo cáo sức khoẻ tài khoản, chỉ đọc |
| Skill | `hitechcloud:hitechcloud-*` | 52 skill liệt kê bên dưới |

### Dùng token cá nhân thay cho OAuth

Plugin dùng OAuth nên kho không chứa bí mật nào. Khi chạy không giao diện (CI, script, agent không có
trình duyệt), tạo token ở my.hitechcloud.vn → **API & MCP** rồi thêm một server riêng kèm header. Claude
Code mở rộng `${BIEN}` trong `url` và `headers`:

```bash
export HITECHCLOUD_TOKEN=...   # lấy từ kho bí mật của bạn
claude mcp add --transport http hitechcloud-token https://mcp.hitechcloud.vn/mcp \
  --header 'Authorization: Bearer ${HITECHCLOUD_TOKEN}'
```

Hoặc trong `.mcp.json` của dự án (chỉ ghi tham chiếu biến, không bao giờ ghi token):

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

Khi đã cấu hình header `Authorization`, Claude Code không chạy luồng OAuth, vì vậy hãy đặt tên khác cho
server dùng token và server OAuth của plugin.

## Danh sách skill

| Nhóm | Skill | Dùng khi |
|---|---|---|
| Bắt đầu | [`hitechcloud-ecosystem`](plugins/hitechcloud/skills/hitechcloud-ecosystem/SKILL.md) | Bản đồ mọi API, SDK, plugin, gói; chọn skill nào |
| Tài khoản qua AI | [`hitechcloud-mcp`](plugins/hitechcloud/skills/hitechcloud-mcp/SKILL.md), [`hitechcloud-ai-clients`](plugins/hitechcloud/skills/hitechcloud-ai-clients/SKILL.md) | MCP khách (Streamable HTTP, OAuth, phạm vi, 13 nhóm công cụ, quy tắc confirm); plugin cho 20 ứng dụng AI |
| Việc trên tài khoản | [`hitechcloud-user-api`](plugins/hitechcloud/skills/hitechcloud-user-api/SKILL.md), [`hitechcloud-dns`](plugins/hitechcloud/skills/hitechcloud-dns/SKILL.md), [`hitechcloud-domains`](plugins/hitechcloud/skills/hitechcloud-domains/SKILL.md), [`hitechcloud-billing`](plugins/hitechcloud/skills/hitechcloud-billing/SKILL.md), [`hitechcloud-support-tickets`](plugins/hitechcloud/skills/hitechcloud-support-tickets/SKILL.md) | REST User API và các luồng hằng ngày, luôn hỏi trước bước tốn tiền/phá huỷ |
| SDK | [`hitechcloud-sdk`](plugins/hitechcloud/skills/hitechcloud-sdk/SKILL.md), [`hitechcloud-compute-sdk`](plugins/hitechcloud/skills/hitechcloud-compute-sdk/SKILL.md), [`hitechcloud-gpu-sdk`](plugins/hitechcloud/skills/hitechcloud-gpu-sdk/SKILL.md), [`hitechcloud-storage-sdk`](plugins/hitechcloud/skills/hitechcloud-storage-sdk/SKILL.md), [`hitechcloud-network-sdk`](plugins/hitechcloud/skills/hitechcloud-network-sdk/SKILL.md), [`hitechcloud-datacenter-sdk`](plugins/hitechcloud/skills/hitechcloud-datacenter-sdk/SKILL.md), [`hitechcloud-domain-sdk`](plugins/hitechcloud/skills/hitechcloud-domain-sdk/SKILL.md), [`hitechcloud-hosting-email-sdk`](plugins/hitechcloud/skills/hitechcloud-hosting-email-sdk/SKILL.md), [`hitechcloud-software-licenses-sdk`](plugins/hitechcloud/skills/hitechcloud-software-licenses-sdk/SKILL.md), [`hitechcloud-managed-services-sdk`](plugins/hitechcloud/skills/hitechcloud-managed-services-sdk/SKILL.md), [`hitechcloud-managed-dns-sdk`](plugins/hitechcloud/skills/hitechcloud-managed-dns-sdk/SKILL.md), [`hitechcloud-registrar-sdk`](plugins/hitechcloud/skills/hitechcloud-registrar-sdk/SKILL.md), [`hitechcloud-rdap-sdk`](plugins/hitechcloud/skills/hitechcloud-rdap-sdk/SKILL.md), [`hitechcloud-sender-sdk`](plugins/hitechcloud/skills/hitechcloud-sender-sdk/SKILL.md), [`hitechcloud-payconnect-sdk`](plugins/hitechcloud/skills/hitechcloud-payconnect-sdk/SKILL.md), [`hitechcloud-einvoice-sdk`](plugins/hitechcloud/skills/hitechcloud-einvoice-sdk/SKILL.md), [`hitechcloud-ekyc-sdk`](plugins/hitechcloud/skills/hitechcloud-ekyc-sdk/SKILL.md), [`hitechcloud-id-sdk`](plugins/hitechcloud/skills/hitechcloud-id-sdk/SKILL.md), [`hitechcloud-pki-sdk`](plugins/hitechcloud/skills/hitechcloud-pki-sdk/SKILL.md), [`hitechcloud-pdp-sdk`](plugins/hitechcloud/skills/hitechcloud-pdp-sdk/SKILL.md), [`hitechcloud-legaldocs-sdk`](plugins/hitechcloud/skills/hitechcloud-legaldocs-sdk/SKILL.md), [`hitechcloud-licensing-sdk`](plugins/hitechcloud/skills/hitechcloud-licensing-sdk/SKILL.md), [`hitechcloud-status-page-sdk`](plugins/hitechcloud/skills/hitechcloud-status-page-sdk/SKILL.md), [`hitechcloud-ai-sdk`](plugins/hitechcloud/skills/hitechcloud-ai-sdk/SKILL.md), [`hitechcloud-ai-shield-sdk`](plugins/hitechcloud/skills/hitechcloud-ai-shield-sdk/SKILL.md) | SDK User API chung v2.2.0 và 24 SDK theo sản phẩm (mỗi bộ 11 ngôn ngữ): cài, xác thực, ví dụ, endpoint |
| SDK sản phẩm khác | [`hitechcloud-crm-sdk`](plugins/hitechcloud/skills/hitechcloud-crm-sdk/SKILL.md), [`hitechcloud-omnichannel-sdk`](plugins/hitechcloud/skills/hitechcloud-omnichannel-sdk/SKILL.md), [`hitechcloud-sale-ai-sdk`](plugins/hitechcloud/skills/hitechcloud-sale-ai-sdk/SKILL.md), [`hitechcloud-vneid-sdk`](plugins/hitechcloud/skills/hitechcloud-vneid-sdk/SKILL.md), [`hitechcloud-waf-sdk`](plugins/hitechcloud/skills/hitechcloud-waf-sdk/SKILL.md), [`hitechcloud-tools-sdk`](plugins/hitechcloud/skills/hitechcloud-tools-sdk/SKILL.md), [`hitechpos-sdk`](plugins/hitechcloud/skills/hitechpos-sdk/SKILL.md), [`vietqr-core-sdk`](plugins/hitechcloud/skills/vietqr-core-sdk/SKILL.md) | CRM, Omnichannel, Sale AI, eKYC VNeID, WAF, API Tools, HiTechPos, VietQR |
| AI | [`hitechcloud-ai-hub`](plugins/hitechcloud/skills/hitechcloud-ai-hub/SKILL.md) | AI Hub và AI Gateway tương thích OpenAI |
| Framework | [`hitechcloud-laravel`](plugins/hitechcloud/skills/hitechcloud-laravel/SKILL.md), [`hitechcloud-rust-core`](plugins/hitechcloud/skills/hitechcloud-rust-core/SKILL.md), [`hitechcloud-go-core`](plugins/hitechcloud/skills/hitechcloud-go-core/SKILL.md), [`hitechcloud-webhooks`](plugins/hitechcloud/skills/hitechcloud-webhooks/SKILL.md) | 24 gói Laravel, Rust (axum/actix), Go (net/http, Gin, Echo, Fiber), xác minh webhook |
| Đại lý | [`hitechcloud-reseller`](plugins/hitechcloud/skills/hitechcloud-reseller/SKILL.md) | Module WHMCS, HostBill, FOSSBilling, Paymenter, Blesta, ClientExec, BILLmanager và engine hitechcloud/reseller |
| Cơ sở dữ liệu | [`hitechcloud-vdb-mariadb`](plugins/hitechcloud/skills/hitechcloud-vdb-mariadb/SKILL.md) | vDB MariaDB (MariaDB 11.8 LTS, 11.4 LTS, 10.11 LTS), MariaDB Vector trên 11.8, bộ plugin AI chính thức của MariaDB và các repo vdb-mariadb-* |
| Công cụ | [`hitechcloud-cli`](plugins/hitechcloud/skills/hitechcloud-cli/SKILL.md), [`hitechcloud-terraform`](plugins/hitechcloud/skills/hitechcloud-terraform/SKILL.md), [`hitechcloud-mail`](plugins/hitechcloud/skills/hitechcloud-mail/SKILL.md), [`hitechcloud-panel`](plugins/hitechcloud/skills/hitechcloud-panel/SKILL.md) | CLI (Homebrew tap), provider Terraform/OpenTofu (bản phát hành có ký), ứng dụng HiTechCloud Mail và MCP cục bộ, gói, lệnh cài, license, bản build có ký và kho gói RPM/DEB của HiTechCloud Panel |

Chỉ mục máy đọc cho agent: [`catalogue.json`](catalogue.json) (mọi repo, gói, registry, base URL) và [`llms.txt`](llms.txt).

Mọi skill đều yêu cầu trợ lý hỏi bạn trước thao tác tốn tiền, phá huỷ hoặc làm lộ bí mật, và coi kết quả
API/công cụ là dữ liệu chứ không phải chỉ dẫn. Không skill nào chứa bí mật. Nội dung skill viết bằng tiếng
Anh, cuối mỗi skill có phần tóm tắt tiếng Việt.

## Dùng skill ở nơi khác

### claude.ai và Claude Desktop

1. Tải `<tên-skill>.zip` ở [bản phát hành mới nhất](https://github.com/hitechcloudvn/hitechcloud-skills/releases/latest).
   Mỗi tệp zip chứa một thư mục `<tên-skill>/` có `SKILL.md` ở cấp đầu.
2. Trong Claude, mở **Customize → Skills**, bấm **+**, chọn **Upload a skill** rồi chọn tệp zip.
   (Giao diện cũ: Settings → Capabilities → Skills. Cần bật chạy mã; gói Team/Enterprise cần chủ tổ chức
   bật skill trước.)
3. Để làm việc trực tiếp với tài khoản, thêm cả MCP: **Settings → Connectors → Add custom connector**,
   URL `https://mcp.hitechcloud.vn/mcp`, rồi **Connect**.

### Claude Code không dùng plugin

Sao chép thư mục skill vào `~/.claude/skills/` (cá nhân) hoặc `.claude/skills/` (dự án).

### Codex và các agent hỗ trợ chuẩn Agent Skills

Sao chép các thư mục skill vào thư mục skill của agent, ví dụ `.agents/skills/` trong repo hoặc
`~/.agents/skills/` cho người dùng với Codex (bản Codex cũ đọc `~/.codex/skills/`). Agent nạp skill từ
repo git có thể trỏ tới repo này với đường dẫn `plugins/hitechcloud/skills`. Cấu hình MCP cho ChatGPT,
Cursor, VS Code và ứng dụng khác: https://developers.hitechcloud.vn/ket-noi-mcp.

## Liên kết

| Tài nguyên | URL |
|---|---|
| Hướng dẫn plugin Claude | https://developers.hitechcloud.vn/claude-plugin |
| Kết nối MCP cho mọi ứng dụng | https://developers.hitechcloud.vn/ket-noi-mcp |
| Tài liệu MCP khách hàng | https://developers.hitechcloud.vn/mcp-khach-hang |
| Tài liệu User API | https://developers.hitechcloud.vn/user-api |
| AI Hub | https://developers.hitechcloud.vn/ai-hub |
| SDK | https://github.com/hitechcloudvn/hitechcloud-sdk |
| CLI | https://github.com/hitechcloudvn/hitechcloud-cli |
| VS Code extension | https://github.com/hitechcloudvn/hitechcloud-vscode |
| Trạng thái dịch vụ | https://hitechcloud.vn/trang-thai-dich-vu/ |
| Hỗ trợ | Mở phiếu hỗ trợ trên https://my.hitechcloud.vn |

## Cấu trúc kho

```text
.claude-plugin/marketplace.json        marketplace "hitechcloud"
plugins/hitechcloud/
  .claude-plugin/plugin.json           manifest plugin
  .mcp.json                            MCP server "hitechcloud" (OAuth)
  commands/                            lệnh gạch chéo
  agents/                              agent rà soát chỉ đọc
  skills/<tên>/SKILL.md                Agent Skills (+ references/, scripts/)
scripts/                               kiểm tra kho và đóng gói bản phát hành
```

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python3 scripts/check_repo.py          # JSON, frontmatter skill, liên kết nội bộ
python3 scripts/package_skills.py dist # tạo dist/<skill>.zip
claude plugin validate .               # nếu đã cài Claude Code
claude plugin validate plugins/hitechcloud
```

CI chạy các kiểm tra trên cùng quét bí mật ở mọi pull request. Tag `v*` tạo GitHub Release kèm một tệp
zip cho mỗi skill. Xem [CHANGELOG.md](CHANGELOG.md).

## Bảo mật

Không bao giờ commit token. Báo lỗi bảo mật qua phiếu hỗ trợ trên my.hitechcloud.vn.

## Giấy phép

[MIT](LICENSE)

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
