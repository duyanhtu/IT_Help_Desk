# Lộ Trình Phát Triển (Development Plan) — IT Help Desk

Lộ trình phát triển được chia thành **4 giai đoạn (Phases)** nhỏ gọn để luôn có sản phẩm chạy được trên môi trường Cloud sau mỗi cột mốc.

---

## Tổng quan tiến độ các giai đoạn

| Giai đoạn | Tên giai đoạn | Mục tiêu trọng tâm | Trạng thái |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Foundation & Core Ticketing | Khung Solution, Component Library, kết nối SharePoint động, tạo & xem Ticket cơ bản | 🟡 Đang thực hiện |
| **Phase 2** | Agent Workspace & SLA Engine | Phân công xử lý, tính toán tự động hạn SLA, theo dõi và cảnh báo quá hạn | ⚪ Kế hoạch |
| **Phase 3** | Approvals, Notifications & AI | Quy trình phê duyệt, gửi Adaptive Card Teams/Email, gợi ý xử lý bằng AI (`AIResolution`) | ⚪ Kế hoạch |
| **Phase 4** | Admin Portal & Production ALM | Màn hình cấu hình danh mục/SLA, Dashboard thống kê, đóng gói Managed lên UAT/Prod | ⚪ Kế hoạch |

---

## Chi tiết từng giai đoạn

### Phase 1: Foundation & Core Ticketing (Phiên bản `1.0` → `1.1`)
- [x] Khởi tạo `ITHelpDeskSolution` với Publisher `ithd_`.
- [x] Cấu hình biến môi trường `ithd_env_site`, `ithd_env_it_support_ticket` và Connection Reference `ithd_env_sharepoint_connector`.
- [x] Xây dựng Component Library `ithd_library_5732b` với thanh điều hướng `cmpSideBar` (hỗ trợ Light/Dark & thu gọn).
- [x] Kết nối Canvas App với SharePoint List `IT Support Ticket` và thử nghiệm tạo mới Ticket (`btnCreateTicket`).
- [x] Xây dựng Cloud Flow `Get Detail IT Support Ticket` bắt sự kiện tạo Ticket mới và trích xuất JSON chi tiết.
- [ ] Hoàn thiện Form tạo Ticket đầy đủ trường (`Title`, `Category`, `Department`, `Location`, `Severity`, `Description`, `Attachments`).
- [ ] Xây dựng màn hình danh sách Ticket của tôi (*My Tickets*) và chi tiết Ticket (*Ticket Detail*) đảm bảo 100% Delegatable.

### Phase 2: Agent Workspace & SLA Engine (Phiên bản `1.2`)
- [ ] Khởi tạo SharePoint List `Categories & SLA` (`ithd_env_categories_sla`) lưu thời gian chuẩn cho Assignment SLA và Resolution SLA.
- [ ] Mở rộng Flow xử lý khi tạo mới Ticket: tự động sinh mã `TicketID` và tính mốc `AssignmentDueAt`, `ResolutionDueAt`.
- [ ] Xây dựng màn hình Hàng đợi IT (*IT Queue*) cho IT Agent / IT Lead: nhận việc, giao việc (`AssignedTo`, `SubAssignedTo`), cập nhật trạng thái (`Status`).
- [ ] Xây dựng Scheduled Flow quét định kỳ cập nhật `AssignmentSLAStatus` và `ResolutionSLAStatus`.

### Phase 3: Approvals, Notifications & AI Assist (Phiên bản `1.3`)
- [ ] Xây dựng nhóm Flow gửi thông báo qua Email / Microsoft Teams khi tạo mới, phân công và hoàn tất Ticket.
- [ ] Tích hợp luồng Phê duyệt (Power Automate Approvals) cho các Ticket yêu cầu cấp quyền hoặc thiết bị.
- [ ] Tích hợp bước sinh gợi ý khắc phục tự động vào trường `AIResolution` ngay khi Ticket mới được tạo.

### Phase 4: Admin Portal, Analytics & Production Release (Phiên bản `2.0`)
- [ ] Xây dựng màn hình Quản trị (*Settings / Admin*) để cấu hình danh mục và định mức SLA trực tiếp trên App.
- [ ] Xây dựng màn hình Tổng quan KPI (*Dashboard*) theo dõi tỷ lệ đạt SLA.
- [ ] Chuẩn hóa file cấu hình `deployment-settings.json` và triển khai gói **Managed Solution** sang môi trường UAT & Production.
