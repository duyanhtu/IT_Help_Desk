# ADR-002: Sử dụng SharePoint Online kết hợp Environment Variables cho tầng dữ liệu

- **Trạng thái:** Đã phê duyệt (Accepted)
- **Ngày quyết định:** 2026-11-26
- **Thành phần liên quan:** `ithd_env_site`, `ithd_env_it_support_ticket`, `ithd_env_sharepoint_connector`

## 1. Bối cảnh
Toàn bộ người dùng nội bộ đều đã có giấy phép Microsoft 365 tiêu chuẩn (bao gồm SharePoint Online, Power Apps và Power Automate Standard Connectors). Nếu sử dụng Dataverse hoặc SQL Server làm cơ sở dữ liệu chính sẽ phát sinh yêu cầu giấy phép Power Apps Premium cho toàn bộ nhân viên gửi Ticket. Tuy nhiên, dùng SharePoint Online truyền thống thường gặp 2 rủi ro lớn:
1. Dính cứng URL Site Dev khi chuyển sang UAT/Prod.
2. Lỗi giới hạn 2.000 dòng (Non-delegable queries) khi số lượng Ticket tăng cao.

## 2. Quyết định
1. Chọn **SharePoint Online Lists** làm tầng lưu trữ dữ liệu cho hệ thống IT Help Desk để tối ưu chi phí bản quyền Microsoft 365 sẵn có.
2. Bắt buộc tham số hóa 100% kết nối SharePoint bằng **Data Source Environment Variables** (`ithd_env_site` loại `dataset` và `ithd_env_it_support_ticket` loại `table`) cùng **Connection Reference** (`ithd_env_sharepoint_connector`).
3. Áp dụng cổng kiểm soát **Delegation Gate** bắt buộc cho mọi công thức Power Fx và đánh chỉ mục (Indexed Columns) trên SharePoint List.

## 3. Hệ quả
- **Tích cực:**
  - Tận dụng 100% giấy phép Microsoft 365 tiêu chuẩn, không phát sinh chi phí Premium license cho người dùng cuối.
  - Triển khai ALM sang môi trường UAT/Production sạch sẽ thông qua `--settings-file` mà không cần mở lại App hay Flow sửa URL.
- **Ràng buộc kỹ thuật:**
  - Cần tuân thủ nghiêm ngặt quy tắc truy vấn Delegatable (xem `ai-architecture/checklists/delegation-security-gate.md`) và thiết lập phân quyền Item-level / List-level chặt chẽ trên SharePoint.
