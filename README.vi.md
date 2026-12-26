> [English](README.md) | **Tiếng Việt**

# HiTechCloud Skills

[![CI](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-skills/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Bộ [Agent Skills](https://agentskills.io), plugin Claude Code và marketplace plugin chính thức của
[HiTechCloud](https://hitechcloud.vn). Giúp trợ lý AI làm việc an toàn, có tài liệu với tài khoản
HiTechCloud của bạn: dịch vụ và VPS, tên miền, DNS, hoá đơn, phiếu hỗ trợ, User API, AI Hub, CLI và SDK.

Kho này đồng thời là:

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
| MCP server | `hitechcloud` | `https://mcp.hitechcloud.vn/mcp`, Streamable HTTP, OAuth 2.1 |
| Lệnh | `/hitechcloud:services [mã hoặc từ lọc]` | Danh sách dịch vụ, trạng thái, hạn (chỉ đọc) |
| Lệnh | `/hitechcloud:dns <tên miền> [thay đổi]` | Xem bản ghi; lập kế hoạch thay đổi, chỉ áp dụng khi bạn duyệt |
| Lệnh | `/hitechcloud:domain-check <tên miền...>` | Còn trống không và giá (chỉ đọc) |
| Lệnh | `/hitechcloud:invoices [unpaid\|all\|mã]` | Hoá đơn, số dư, tổng theo đơn vị tiền (không thanh toán) |
| Lệnh | `/hitechcloud:ticket [số phiếu \| new: ...]` | Đọc phiếu hoặc soạn phiếu mới để bạn duyệt |
| Agent | `hitechcloud:hitechcloud-account-reviewer` | Báo cáo sức khoẻ tài khoản, chỉ đọc |
| Skill | `hitechcloud:hitechcloud-*` | Chín skill liệt kê bên dưới |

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

| Skill | Dùng khi |
|---|---|
| [`hitechcloud-user-api`](plugins/hitechcloud/skills/hitechcloud-user-api/SKILL.md) | Gọi REST User API bằng token: base URL (production, OTE, legacy), xác thực, thử lại; kèm client Python không phụ thuộc |
| [`hitechcloud-mcp`](plugins/hitechcloud/skills/hitechcloud-mcp/SKILL.md) | MCP khách hàng: kết nối, phạm vi, quy tắc `confirm: true`, mã lỗi, dữ liệu không tin cậy |
| [`hitechcloud-dns`](plugins/hitechcloud/skills/hitechcloud-dns/SKILL.md) | Zone và bản ghi, kiểm trước khi xoá, TTL, DNSSEC |
| [`hitechcloud-domains`](plugins/hitechcloud/skills/hitechcloud-domains/SKILL.md) | Tra cứu, WHOIS, đăng ký/gia hạn có xác nhận, nameserver, EPP |
| [`hitechcloud-billing`](plugins/hitechcloud/skills/hitechcloud-billing/SKILL.md) | Hoá đơn, số dư, dịch vụ sắp hết hạn; không tự thanh toán |
| [`hitechcloud-support-tickets`](plugins/hitechcloud/skills/hitechcloud-support-tickets/SKILL.md) | Đọc, soạn, gửi (sau khi duyệt) phiếu hỗ trợ |
| [`hitechcloud-ai-hub`](plugins/hitechcloud/skills/hitechcloud-ai-hub/SKILL.md) | AI Hub và API mô hình kiểu OpenAI (đang triển khai) |
| [`hitechcloud-cli`](plugins/hitechcloud/skills/hitechcloud-cli/SKILL.md) | Công cụ dòng lệnh `hitechcloud` |
| [`hitechcloud-sdk`](plugins/hitechcloud/skills/hitechcloud-sdk/SKILL.md) | Chọn và cấu hình SDK theo ngôn ngữ |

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
