# Product Requirements Document (PRD) — IT Help Desk

## 1. Bài toán & Mục tiêu
Trong doanh nghiệp, các yêu cầu hỗ trợ CNTT (lỗi phần cứng, mạng, phần mềm, cấp quyền tài khoản...) nếu tiếp nhận rời rạc qua chat/email sẽ dẫn đến thất thoát yêu cầu, không đo lường được cam kết thời gian phản hồi/xử lý (**SLA**), và thiếu dữ liệu lịch sử để tối ưu vận hành.

**IT Help Desk Solution** giải quyết bài toán bằng một nền tảng tập trung trên hệ sinh thái Microsoft 365 sẵn có của doanh nghiệp:
- Giao diện trực quan cho nhân viên gửi & theo dõi Ticket nhanh chóng.
- Không gian làm việc tập trung cho đội ngũ IT phân công, xử lý, theo dõi SLA và nhận gợi ý xử lý từ AI (`AIResolution`).
- Quy trình tự động hóa thông báo, cảnh báo quá hạn SLA và phê duyệt thông qua Power Automate.

---

## 2. Vai trò người dùng (User Roles)

| Mã Role | Tên vai trò | Trách nhiệm chính |
| :--- | :--- | :--- |
| **R01 — Requester** | Nhân viên (Người gửi yêu cầu) | Tạo mới Ticket, đính kèm hình ảnh/tài liệu, theo dõi tiến độ xử lý, xác nhận kết quả hoàn thành hoặc yêu cầu mở lại Ticket. |
| **R02 — IT Agent** | Chuyên viên hỗ trợ CNTT | Tiếp nhận Ticket được giao (`AssignedTo` / `SubAssignedTo`), cập nhật tiến độ, tham khảo gợi ý `AIResolution`, ghi nhận cách khắc phục (`Resolution`) và đóng Ticket đúng hạn SLA. |
| **R03 — IT Lead** | Trưởng nhóm / Điều phối IT | Giám sát toàn bộ hàng đợi Ticket, điều phối/chuyển giao Ticket giữa các IT Agent, xử lý các ca vi phạm hoặc sắp vi phạm SLA, xem báo cáo hiệu suất. |
| **R04 — Approver** | Cấp phê duyệt | Phê duyệt hoặc từ chối các yêu cầu CNTT cần cấp quyền/mua sắm thiết bị trước khi chuyển sang bước thực thi. |
| **R05 — Admin** | Quản trị hệ thống | Quản lý danh mục (`Category`), mức độ ưu tiên & cấu hình thời gian SLA, cấu hình phân công tự động. |

---

## 3. Phạm vi chức năng cốt lõi (Functional Scope)

### 3.1. Phân hệ Quản lý Ticket (`01-ticketing`)
- Tạo mới Ticket với thông tin chuẩn hóa: Tiêu đề (`Title`), Mô tả chi tiết (`Description`), Danh mục (`Category`), Phòng ban (`Department`), Vị trí (`Location`), Mức độ nghiêm trọng (`Severity`), và Tệp đính kèm (`Attachments`).
- Tự động sinh mã định danh `TicketID` chuẩn hóa (ví dụ: `ITHD-YYYYMMDD-XXXX`).
- Xem danh sách Ticket cá nhân (Requester) và hàng đợi xử lý (IT Agent / IT Lead) kèm bộ lọc tìm kiếm nhanh.
- Cập nhật trạng thái vòng đời Ticket, người phụ trách chính (`AssignedTo`), người phối hợp (`SubAssignedTo`), ghi chú xử lý (`Resolution`, `ResolutionResult`) và gợi ý AI (`AIResolution`).

### 3.2. Phân hệ Cam kết chất lượng & Cảnh báo SLA (`02-sla-escalation`)
- Theo dõi độc lập 2 mốc SLA trên mỗi Ticket:
  1. **Assignment SLA:** Hạn phân công (`AssignmentDueAt`, `AssignedAt`, `AssignmentSLAStatus`).
  2. **Resolution SLA:** Hạn xử lý dứt điểm (`SLAStartAt`, `ResolutionDueAt`, `ResolvedAt`, `ResolutionSLAStatus`).
- Tự động đổi trạng thái cảnh báo (*On Track* → *Warning* → *Breached*) và gửi thông báo leo thang (Escalation) cho IT Lead khi sắp hoặc đã quá hạn.

### 3.3. Phân hệ Phê duyệt & Thông báo (`03-approvals`)
- Gửi yêu cầu phê duyệt tự động qua Power Automate / Teams đối với các danh mục yêu cầu cần cấp quản lý duyệt.
- Gửi thông báo qua Email / Microsoft Teams Adaptive Card tại các mốc sự kiện chính: tạo mới Ticket, đã phân công Agent, cần bổ sung thông tin, đã giải quyết xong.

### 3.4. Phân hệ Quản trị cấu hình (`04-admin-portal`)
- Cấu hình danh mục sự cố/yêu cầu, ma trận thời gian phản hồi & xử lý SLA theo `Severity`, và danh sách nhân sự trực hỗ trợ mà không cần sửa lại mã nguồn ứng dụng.

---

## 4. Yêu cầu phi chức năng (Non-Functional Requirements)
1. **Khả năng mở rộng dữ liệu:** Toàn bộ màn hình danh sách/tra cứu trên Canvas App phải vận hành mượt mà khi SharePoint List vượt mốc **2.000 – 50.000+ Ticket** (tuân thủ nghiêm ngặt quy tắc Delegation).
2. **Đa môi trường (ALM Ready):** Chuyển đổi trơn tru giữa Dev → UAT → Production chỉ bằng cách thay đổi giá trị Environment Variables và Connection References khi import Solution, không chỉnh sửa code.
3. **Trải nghiệm giao diện (UX/UI):** Giao diện hiện đại trên form factor Tablet/Desktop (`1527 × 629`), hỗ trợ chuyển đổi giao diện Sáng/Tối (`Light` / `Dark`) đồng bộ với Component Library.
