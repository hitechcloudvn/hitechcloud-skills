---
name: hitechcloud-ai-hub
description: Use HiTechCloud AI Hub and its OpenAI-compatible model API (https://ai-mcpgw.hitechcloud.vn/v1) from code - list models, chat completions with streaming, embeddings, API keys and usage. Use when the user wants to call HiTechCloud-hosted AI models, point an OpenAI-compatible SDK or tool at HiTechCloud, or asks about AI Hub (MCP marketplace, skills, chat, models, keys, usage). The service is still being rolled out.
license: MIT
compatibility: Needs network access to ai-mcpgw.hitechcloud.vn and an AI Hub API key. Works with any OpenAI-compatible client library.
metadata:
  author: HiTechCloud
  version: "0.1.0"
  docs: https://developers.hitechcloud.vn/ai-hub
  status: rolling-out
---

# HiTechCloud AI Hub

> **Status: being rolled out.** The endpoints below may not answer yet. If a call fails with a 5xx or
> connection error, tell the user the service is still being deployed and point them to
> https://developers.hitechcloud.vn/ai-hub and https://hitechcloud.vn/trang-thai-dich-vu/ rather than
> retrying in a loop.

## What it is

1. **AI Hub** (`https://ai-hub.hitechcloud.vn`) is the single customer interface: MCP marketplace,
   skills, chat, models, API keys, usage. Sign-in is HiTechCloud ID. Payments go through invoices on
   my.hitechcloud.vn.
2. **Model API** for code: `https://ai-mcpgw.hitechcloud.vn/v1`, OpenAI-compatible:
   `GET /models`, `POST /chat/completions` (streaming via SSE), `POST /embeddings`.
   Create the API key in AI Hub. Keep it in an environment variable such as `HITECHCLOUD_AI_API_KEY`.

## Examples

```bash
curl -s https://ai-mcpgw.hitechcloud.vn/v1/models \
  -H "Authorization: Bearer $HITECHCLOUD_AI_API_KEY"

curl -sN https://ai-mcpgw.hitechcloud.vn/v1/chat/completions \
  -H "Authorization: Bearer $HITECHCLOUD_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "<model id from /models>", "stream": true,
       "messages": [{"role": "user", "content": "Xin chào"}]}'
```

```python
from openai import OpenAI
import os

client = OpenAI(base_url="https://ai-mcpgw.hitechcloud.vn/v1",
                api_key=os.environ["HITECHCLOUD_AI_API_KEY"])
models = client.models.list()
reply = client.chat.completions.create(
    model=models.data[0].id,
    messages=[{"role": "user", "content": "Summarise this text in Vietnamese: ..."}],
)
print(reply.choices[0].message.content)
```

## Rules

1. Always pick the model ID from `GET /models`; do not hard-code names you have not seen there.
2. Usage is billed against the customer's AI wallet. Before running large batches (many requests,
   long documents, embeddings of big corpora) estimate the volume and ask the user.
3. Never put the API key in source code, prompts, logs or commits.
4. The AI Hub key is separate from User API and MCP tokens; do not mix them.

## Tóm tắt tiếng Việt

**Đang triển khai**: endpoint có thể chưa phản hồi; nếu lỗi 5xx hãy báo người dùng dịch vụ đang được dựng,
không thử lại liên tục. AI Hub `https://ai-hub.hitechcloud.vn` là giao diện khách duy nhất (marketplace MCP,
skill, chat, mô hình, khoá API, usage). API mô hình kiểu OpenAI `https://ai-mcpgw.hitechcloud.vn/v1`
(`/models`, `/chat/completions` stream SSE, `/embeddings`), khoá tạo trong AI Hub, cất trong biến môi trường.
Chọn model từ `/models`; hỏi người dùng trước khi chạy khối lượng lớn vì có tính phí.
