# F002 — Kiến Trúc Hybrid SPA-like cho IT Help Desk Canvas App

- **Mã tính năng:** `F002`
- **Phân hệ:** `01-ticketing` (xuyên suốt toàn bộ Canvas App)
- **Trạng thái:** `Implemented` (Published trên Power Apps Cloud & đã đồng bộ Solution)
- **Vai trò sử dụng:** `Employee` (Requester), `Tier1`, `Tier2`, `Manager` (Admin/IT Lead)

---

## 1. Nguyên Tắc Kiến Trúc Hybrid
- **Screen = Module / Ngữ cảnh nghiệp vụ lớn** (chỉ giữ 6 màn hình chính).
- **Tab = State bên trong Screen** (chuyển view bằng biến `varTicketView`, `varTicketDetailTab`, `varAdminTab`, không gọi `Navigate()`).
- **Component = UI dùng lại** (`cmpSideBar` từ `ithd_library_5732b`, `ModernTabList`, `ModernBadge`, `ModernAvatar`, `ModernSpinner`, hộp thoại xác nhận & lớp phủ loading dùng chung).
- **Container = Vùng UI thay đổi theo tab** (`Visible` gắn với biến tab).
- **Variable = Điều khiển navigation/state** theo chuẩn hóa 3 nhóm.
- **2-Tier Data Strategy:**
  - **Master / Config Data → Collection** (`Concurrent(ClearCollect(...))` 1 lần trong `App.OnStart`): `colSLAMatrix`, `colAssignmentRules`, `colCategories`, `colLocations`, `colSeverities`, `colAppConfig`, `colKnowledgeArticles`.
  - **Transaction Data → Truy vấn trực tiếp có Delegation lên SharePoint** (`'IT Support Ticket'`), tuyệt đối không `ClearCollect(colAllTickets, 'IT Support Ticket')`.

---

## 2. Sơ Đồ 6 Màn Hình Chính

| # | Screen | Vai trò nghiệp vụ | Điều hướng nội bộ |
| :--- | :--- | :--- | :--- |
| 1 | `scrHome` | Dashboard tổng quan thích ứng theo `varUserRole` (Employee vs Tier1/Tier2/Manager) | Containers KPI + Recent Tickets + Quick Actions |
| 2 | `scrTicketList` | Danh sách Ticket kiểu SPA-like | Tabs (`MyTickets`, `AssignedToMe`, `TeamTickets`, `AllTickets`) + Filter Bar (Search/Status/Severity/Category) + List/Card Toggle |
| 3 | `scrTicketDetail` | Xử lý chi tiết Ticket (luôn đọc `varSelectedTicket`, không đọc `galTickets.Selected`) | Tabs + Containers (`conOverview`, `conAssignment`, `conSLA`, `conActivity`) + Dialog xác nhận & Loading |
| 4 | `scrCreateTicket` | Tạo mới Ticket (business context riêng) | Form chuẩn hóa + SLA Preview + Lưu Draft / Gửi → `Navigate(scrTicketDetail, ScreenTransition.None)` |
| 5 | `scrKnowledge` | Cơ sở tri thức (Knowledge Base) | Search + Category Filter + Split-pane Article Viewer + Quick Create Ticket |
| 6 | `scrAdmin` | Quản trị cấu hình (1 màn hình duy nhất) | Tabs + Containers (`conSLAMatrix`, `conAssignmentRules`, `conCategories`, `conConfiguration`) |

---

## 3. Chuẩn Hóa Quản Lý Trạng Thái (State Management)

### 3.1. Navigation State
- `varCurrentModule`: `"Dashboard"` | `"Tickets"` | `"CreateTicket"` | `"Knowledge"` | `"Admin"`
- `varTicketView`: `"MyTickets"` | `"AssignedToMe"` | `"TeamTickets"` | `"AllTickets"`
- `varTicketDetailTab`: `"Overview"` | `"Assignment"` | `"SLA"` | `"Activity"`
- `varAdminTab`: `"SLAMatrix"` | `"AssignmentRules"` | `"Categories"` | `"Configuration"`

### 3.2. Current Context
- `varCurrentUser`: `User()` (cache tại `App.OnStart`)
- `varCurrentUserEmail`: `User().Email` (dùng trong `Filter` để đảm bảo 100% Delegation trên SharePoint)
- `varUserRole`: `"Employee"` | `"Tier1"` | `"Tier2"` | `"Manager"`
- `varSelectedTicket`: Bản ghi Ticket hiện tại từ `'IT Support Ticket'`
- `varSelectedAssignment`: Bản ghi quy tắc phân công đang chọn trong `colAssignmentRules`

### 3.3. UI State
- `varIsLoading`: `Boolean`
- `varShowDialog`: `Boolean`
- `varDialogType`: `"CloseTicket"` | `"RejectTicket"` | `"CancelTicket"` | `"EscalateTicket"` | `""`
- `varIsEditMode`: `Boolean`

---

## 4. Ràng Buộc Kỹ Thuật & Bảo Mật
- Toàn bộ `Navigate(...)` sử dụng `ScreenTransition.None` để chuyển ngữ cảnh tức thì không giật lag.
- Cột người tạo trên SharePoint List `'IT Support Ticket'` là `Author.Email`; cột người xử lý là `AssignedTo.Email`.
- Mọi truy vấn `'IT Support Ticket'` trên `scrHome` và `scrTicketList` phải đảm bảo 100% Delegatable (chỉ dùng `=`, `StartsWith`, `&&`, `||`, `SortByColumns` trên `ID`).
- Mọi thao tác ghi `Patch(...)` bắt buộc bọc `IfError(...)`, bật/tắt `varIsLoading`, cập nhật lại `varSelectedTicket` từ bản ghi trả về của `Patch` và phản hồi bằng `Notify(...)`.
- Quyền UI điều khiển bởi `varUserRole`:
  - Assign / Reassign: `varUserRole in ["Tier1", "Tier2", "Manager"]`
  - Escalate: `varUserRole in ["Tier1", "Tier2"]`
  - Admin Configuration Edit: `varUserRole = "Manager"`
  - *(Lưu ý bảo mật: phân quyền dữ liệu thực tế vẫn phải enforce tại SharePoint / Power Automate Flow.)*
