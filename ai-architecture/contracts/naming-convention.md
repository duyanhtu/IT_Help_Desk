# Quy Ước Đặt Tên (Naming Convention) — IT Help Desk Solution

Mọi thành phần mới tạo trong Solution bắt buộc tuân thủ quy ước dưới đây để AI Agent và lập trình viên đọc hiểu tức thì mà không cần đoán ngữ cảnh.

---

## 1. Thành phần cấp Solution (Dataverse / Power Platform)

- **Publisher Prefix bắt buộc:** `ithd_` (Option Value Prefix: `36518`)
- **Environment Variables:** `ithd_env_<nhom>_<ten>` (chữ thường, nối bằng gạch dưới)
  - Ví dụ hiện có: `ithd_env_site`, `ithd_env_it_support_ticket`
  - Ví dụ mở rộng: `ithd_env_categories_sla`, `ithd_env_teams_channel_id`
- **Connection References:** `ithd_env_<dich_vu>_connector`
  - Ví dụ hiện có: `ithd_env_sharepoint_connector`
  - Ví dụ mở rộng: `ithd_env_outlook_connector`, `ithd_env_teams_connector`, `ithd_env_approvals_connector`

---

## 2. Quy ước đặt tên trong Canvas App & Component Library

### 2.1. Màn hình (Screens)
- Đặt theo dạng `scr<TenNghiepVu>` (PascalCase sau tiền tố `scr`).
  - Ví dụ: `scrDashboard`, `scrMyTickets`, `scrCreateTicket`, `scrTicketDetail`, `scrAgentQueue`, `scrAdminSettings`.
  - *(Lưu ý: `Screen1` hiện có được giữ nguyên tên cho tới khi có kế hoạch refactor đồng bộ để tránh gãy liên kết điều hướng).*

### 2.2. Controls trên màn hình
Cấu trúc: `<tien_to_loai><MaManHinhHoacVung><MucDich>` — bắt buộc **duy nhất trên toàn bộ App**.

| Loại Control | Tiền tố | Ví dụ chuẩn |
| :--- | :--- | :--- |
| Group Container (Horizontal / Vertical) | `con` | `conHeaderBar`, `conTicketFilter` |
| Modern Button / Classic Button | `btn` | `btnCreateTicket`, `btnSubmitForm` |
| Modern Text Input | `txt` | `txtTicketTitle`, `txtSearchKeyword` |
| Modern Combobox / Dropdown | `cmb` / `drp` | `cmbCategory`, `drpSeverity` |
| Modern Date Picker | `dtp` | `dtpResolutionDue` |
| Gallery | `gal` | `galMyTickets`, `galAttachments` |
| Modern Text / Label | `lbl` | `lblTicketStatus`, `lblUserFullName` |
| Image / SVG Icon | `img` / `ico` | `imgBrandLogo`, `icoSlaWarning` |
| Form / Attachment Control | `frm` / `att` | `frmNewTicket`, `attTicketFiles` |
| Canvas Component Instance | `cmp` | `cmpSideBar_1`, `cmpHeader_1` |

### 2.3. Biến & Collection trong Power Fx

| Phạm vi biến | Tiền tố | Quy tắc sử dụng | Ví dụ |
| :--- | :--- | :--- | :--- |
| **Global Variable** (`Set`) | `gbl` | Dùng cho thông tin phiên đăng nhập, role người dùng, cấu hình chung | `gblCurrentUser`, `gblUserRole` |
| **Context Variable** (`UpdateContext` / `Set` cục bộ component) | `loc` | Chỉ dùng trong phạm vi 1 màn hình (đóng/mở popup, tab đang chọn, trạng thái loading) | `locIsSubmitting`, `locShowFilterModal`, `locColorMode` |
| **Collection** (`ClearCollect`) | `col` | Bộ nhớ đệm danh mục nhỏ (<500 dòng) hoặc tệp tạm trước khi lưu | `colCategories`, `colMenuItems` |

---

## 3. Quy ước đặt tên Cloud Flows (Power Automate)

- **Display Name:** `[ITHD] <Nhóm> - <Hành động chính>` (cho các Flow tạo mới từ phiên bản `1.1+`).
  - Ví dụ: `[ITHD] Ticket - On Created Init & Notify`, `[ITHD] SLA - Hourly Breach Scanner`.
  - *(Giữ nguyên tên Flow hiện hữu `Get Detail IT Support Ticket` để bảo toàn lịch sử chạy).*
- **Action Name bên trong Flow:** Dùng tiếng Anh rõ nghĩa, phân tách bằng dấu cách hoặc gạch dưới (`Compose_Item_JSON`, `Get_Ticket_Category_SLA`, `Update_Ticket_SLA_Fields`). Không để tên mặc định vô nghĩa kiểu `Compose 2`, `Compose 3`, `Condition 2`.

---

## 4. Quy ước đặt tên SharePoint Lists & Columns

- **Internal Name của cột khi tạo mới:** Luôn tạo trước bằng tiếng Anh **PascalCase không dấu cách, không ký tự đặc biệt** để tránh SharePoint mã hóa thành `_x0020_`! Sau khi tạo xong mới đổi Display Name nếu cần.
  - Đúng: `TicketID`, `AssignedAt`, `AssignmentDueAt`, `ResolutionSLAStatus`, `SubAssignedTo`.
  - Sai: `Ticket ID` (sẽ bị biến thành `Ticket_x0020_ID`).
