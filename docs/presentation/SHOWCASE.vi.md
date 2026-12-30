<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud Skills"></p>

# Showcase: HiTechCloud Skills

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

52 Agent Skill và plugin Claude Code cho tài khoản, API và SDK HiTechCloud.

Tải về: [PowerPoint](hitechcloud-skills-vi.pptx) · [PDF](hitechcloud-skills-vi.pdf)

## Vì sao dùng skill thay cho câu lệnh dài

| Trước đây | Với dự án này |
| --- | --- |
| Trợ lý đoán mò endpoint hoặc tham số | Mỗi skill ghi đúng lệnh gọi và nơi đọc thêm |
| Mỗi công cụ AI một bộ ghi chú riêng | Một nguồn, chép nguyên văn sang mọi plugin |
| Trợ lý nhiệt tình quá mà trả hoá đơn sớm | Skill nào cũng dặn hỏi trước khi tốn tiền, phá huỷ hay lộ bí mật |

## Bộ skill nói về những gì

<img src="images/features-vi.png" alt="Việc tài khoản; SDK sản phẩm; AI Hub; Framework; Đại lý; Công cụ">

## Skill được dùng thế nào

<img src="images/flow-vi.png" alt="Cài đặt → Nêu việc → Nạp skill → Chạy công cụ → Bạn duyệt">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| plugins/hitechcloud/skills | 52 skill, mỗi skill một thư mục |
| plugins/hitechcloud/commands | Năm lệnh gạch chéo cho Claude Code |
| plugins/hitechcloud/agents | Agent rà soát tài khoản, chỉ đọc |
| .claude-plugin/marketplace.json | Marketplace plugin |
| catalogue.json, llms.txt | Chỉ mục cho máy đọc về repo, gói và URL |

## Bắt đầu trong Claude Code

1. Thêm marketplace và cài plugin
2. Chạy /mcp, xác thực và chọn quyền đọc
3. Thử /hitechcloud:services
4. Nơi khác: tải zip của skill từ bản phát hành mới nhất

```bash
claude plugin marketplace add hitechcloudvn/hitechcloud-skills
claude plugin install hitechcloud@hitechcloud

# inside Claude Code
#   /mcp                               sign in
#   /hitechcloud:services
#   /hitechcloud:dns example.vn
#   /hitechcloud:domain-check example.vn
#   /hitechcloud:invoices unpaid
```

## Điều cần biết

- **Skill là hướng dẫn.** Skill chỉ dẫn cho trợ lý; giới hạn do máy chủ và sự đồng ý của bạn quyết định
- **Dữ liệu thật cần kết nối.** Không có MCP hoặc token thì skill chỉ giải thích, không tra được
- **claude.ai cần code execution.** Bật tính năng này trước khi tải zip của skill lên

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-skills-vi.pdf)
