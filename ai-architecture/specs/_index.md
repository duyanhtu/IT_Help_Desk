# Danh Mục & Tiến Độ Đặc Tả Tính Năng (`specs/_index.md`)

Trạng thái chuẩn: `Draft` → `Approved` → `Implemented` → `Verified`.

| Mã Feature | Tên tính năng | Phân hệ | Spec File | Acceptance Test | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **F001** | Tạo mới Ticket hỗ trợ & Bóc tách chi tiết trên Cloud Flow | `01-ticketing` | [F001-create-ticket.md](./01-ticketing/F001-create-ticket.md) | [F001-create-ticket.test.md](../tests/acceptance/01-ticketing/F001-create-ticket.test.md) | 🟢 Implemented |
| **F002** | Kiến trúc Hybrid SPA-like 6 Screen (Dashboard, TicketList, TicketDetail, Create, Knowledge, Admin) | `01-ticketing` | [F002-hybrid-architecture.md](./01-ticketing/F002-hybrid-architecture.md) | [F002-hybrid-architecture.test.md](../tests/acceptance/01-ticketing/F002-hybrid-architecture.test.md) | 🟢 Implemented |
| **F003** | Hàng đợi xử lý IT & Phân công chuyên viên (`AssignedTo`) | `01-ticketing` | *(Dự kiến)* | *(Dự kiến)* | ⚪ Planned |
| **F004** | Tính toán mốc SLA tự động & Quét cảnh báo quá hạn | `02-sla-escalation` | [02-sla-escalation/](./02-sla-escalation/README.md) | *(Dự kiến)* | ⚪ Planned |
| **F005** | Luồng phê duyệt yêu cầu cấp quyền / thiết bị | `03-approvals` | [03-approvals/](./03-approvals/README.md) | *(Dự kiến)* | ⚪ Planned |
| **F006** | Cổng quản trị cấu hình Danh mục & Định mức SLA | `04-admin-portal` | [04-admin-portal/](./04-admin-portal/README.md) | *(Dự kiến)* | ⚪ Planned |
| **F007** | Hệ Design Tokens tập trung (`App.Formulas` JSON + Admin Theme Config qua SharePoint) | `04-admin-portal` | [F007-design-tokens-theme-config.md](./04-admin-portal/F007-design-tokens-theme-config.md) | [F007-design-tokens-theme-config.test.md](../tests/acceptance/04-admin-portal/F007-design-tokens-theme-config.test.md) | 🟢 Implemented |
