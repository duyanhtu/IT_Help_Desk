# Acceptance Test: F001 — Tạo mới Ticket hỗ trợ

- **Liên kết Spec:** `ai-architecture/specs/01-ticketing/F001-create-ticket.md`
- **Phương pháp:** BDD (Given - When - Then)

---

## Scenario 1: Tạo mới Ticket thành công từ Canvas App và kích hoạt Cloud Flow
- **Given:**
  - Người dùng đã đăng nhập vào **IT Help Desk Canvas App** và có quyền Contribute/Create trên SharePoint List `IT Support Ticket`.
  - Cloud Flow `Get Detail IT Support Ticket` đang ở trạng thái **Turned On**.
- **When:**
  - Người dùng mở `Screen1` và bấm nút **"Tạo Ticket mới"** (`btnCreateTicket`).
- **Then:**
  1. Banner thông báo màu xanh xuất hiện với nội dung: `"Đã tạo thành công item mới lên IT Support Ticket!"`.
  2. Một bản ghi mới xuất hiện trên SharePoint List `IT Support Ticket` với `Title` có tiền tố `"IT Support Ticket - "` và `Author` là người dùng vừa thao tác.
  3. Trong vòng tối đa 3 phút (chu kỳ polling của trigger), Cloud Flow `Get Detail IT Support Ticket` kích hoạt 1 lượt chạy **Succeeded**.
  4. Trong Run History của Flow:
     - Output của `Compose` chứa đúng số nguyên `ID` của bản ghi vừa tạo.
     - Output của `Compose_Item_JSON` chứa đối tượng JSON đầy đủ các trường (`ID`, `Title`, `Description`, `Author`, `Created`...) của bản ghi đó.

---

## Scenario 2: Xử lý lỗi an toàn khi người dùng không có quyền ghi lên SharePoint List
- **Given:**
  - Người dùng mở **IT Help Desk Canvas App** nhưng tài khoản chỉ có quyền Read (hoặc mất kết nối mạng).
- **When:**
  - Người dùng bấm nút **"Tạo Ticket mới"** (`btnCreateTicket`).
- **Then:**
  1. Ứng dụng không bị treo hoặc văng lỗi hệ thống thô.
  2. Nhánh `IfError` bắt được lỗi và hiển thị thông báo `NotificationType.Error` kèm nội dung `"Lỗi khi tạo item: ..."` rõ ràng trên đầu màn hình.
