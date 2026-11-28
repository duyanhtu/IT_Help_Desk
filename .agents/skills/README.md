# Cầu nối Workspace Skills (`.agents/`)

Thư mục `.agents/` kết hợp với file cấu hình 5 dòng [`.agents/skills.json`](../skills.json) đóng vai trò cầu nối để **Antigravity** tự động quét và kích hoạt toàn bộ các quy trình chuẩn nằm trong [`ai-architecture/skills/`](../../ai-architecture/skills/):

- `ithd-sync-solution`: Quy trình kéo và giải nén Solution + Canvas Apps an toàn từ Cloud về máy.
- `ithd-feature-workflow`: Quy trình phát triển tính năng chuẩn theo hướng Contract-First & Spec-Driven.
- `ithd-prepack-audit`: Quy trình rà soát chất lượng trước khi đóng gói `.zip` đẩy lên Cloud.
