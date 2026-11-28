# F001 — Tạo mới Ticket hỗ trợ & Bóc tách chi tiết trên Cloud Flow

- **Mã tính năng:** `F001`
- **Phân hệ:** `01-ticketing`
- **Trạng thái:** `Implemented` (Baseline v1.0, mở rộng Form đầy đủ ở v1.1)
- **Vai trò sử dụng:** `Requester` (Nhân viên), `SystemFlow`

---

## 1. Mục tiêu nghiệp vụ
Cho phép người dùng cuối tạo nhanh bản ghi yêu cầu hỗ trợ CNTT lên danh sách SharePoint **`IT Support Ticket`** từ giao diện **IT Help Desk Canvas App** (kết nối qua biến môi trường), đồng thời tự động kích hoạt Cloud Flow **`Get Detail IT Support Ticket`** để thu thập thông tin chi tiết dưới dạng JSON phục vụ các bước xử lý tự động tiếp theo.

---

## 2. Hợp đồng tham chiếu (Referenced Contracts)
- SharePoint Schema: `ai-architecture/contracts/sharepoint/sp-tickets.yaml`
- Environment Variables: `ithd_env_site`, `ithd_env_it_support_ticket` (`ai-architecture/contracts/env-variables.yaml`)
- Flow Contract: `Get Detail IT Support Ticket` (`ai-architecture/contracts/flows/ticket-lifecycle.yaml`)
- UI Tokens & Sidebar: `ai-architecture/contracts/ui/design-tokens.yaml`, `component-library.yaml`

---

## 3. Thiết kế chi tiết

### 3.1. Trên Canvas App (`ithd_ithelpdeskcanvasapp_49c5a`)
- **Màn hình:** `Screen1`
- **Control chính:** `btnCreateTicket` (`ModernButton`)
  - Nhãn hiển thị: `"Tạo Ticket mới"`
  - Hành vi `OnSelect`:
    ```powerfx
    IfError(
        Patch(
            'IT Support Ticket',
            Defaults('IT Support Ticket'),
            {
                Title: "IT Support Ticket - " & Text(Now(), "dd/mm/yyyy hh:mm:ss"),
                Description: "Ticket được tạo từ IT Help Desk Canvas App"
            }
        );
        Notify("Đã tạo thành công item mới lên IT Support Ticket!", NotificationType.Success),
        Notify("Lỗi khi tạo item: " & FirstError.Message, NotificationType.Error)
    )
    ```
- **Lộ trình nâng cấp (v1.1):** Mở rộng thành Form nhập liệu gồm `txtTicketTitle`, `cmbCategory`, `txtDepartment`, `txtLocation`, `drpSeverity`, `txtDescription`, `attTicketFiles` trước khi gọi `Patch`.

### 3.2. Trên Power Automate Flow (`Get Detail IT Support Ticket`)
- **Trigger:** `When_an_item_is_created` (`GetOnNewItems`) trên `ithd_env_site` / `ithd_env_it_support_ticket` qua `ithd_env_sharepoint_connector`.
- **Actions:**
  1. `Compose`: lấy `@triggerOutputs()?['body/ID']`.
  2. `Compose_Item_JSON` (chạy sau khi `Compose` thành công): lấy toàn bộ đối tượng JSON `@triggerOutputs()?['body']` của Item mới tạo.

---

## 4. Ràng buộc kỹ thuật & An toàn
- Không gắn cứng URL SharePoint Site hay List GUID trong cả Canvas App và Cloud Flow.
- Luôn bọc `Patch(...)` trong `IfError(...)` để hiển thị thông báo rõ ràng nếu mất kết nối hoặc thiếu quyền ghi trên SharePoint.
