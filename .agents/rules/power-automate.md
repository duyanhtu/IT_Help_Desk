---
trigger: glob
glob: "**/Workflows/*.json"
description: Quy chuẩn chỉnh sửa JSON của Power Automate Cloud Flows
---

# Quy tắc Power Automate Flow

1. **Kết nối & Biến môi trường:**
   - Mọi connector SharePoint/Office365 phải trỏ qua Connection Reference (`ithd_env_sharepoint_connector`), tuyệt đối không dùng connection cá nhân trực tiếp.
   - URL Site và List ID phải lấy qua Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`).
2. **Xử lý lỗi (Error Handling):**
   - Các luồng xử lý nghiệp vụ chính phải bọc trong cặp Scope `Try` / `Catch` (`runAfter` khi `Failed`/`TimedOut`).
3. **Tránh sửa tay ID hệ thống:**
   - Không tự ý thay đổi `workflowid`, `metadata` hoặc schema GUID khi chưa kiểm tra lại bằng `pac solution check`.
