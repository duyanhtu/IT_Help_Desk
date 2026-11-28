# Acceptance Tests — F002 Kiến Trúc Hybrid IT Help Desk Canvas App

## TC-01: Điều hướng Module cấp lớn không giật (`ScreenTransition.None`)
- **Given** người dùng đang ở màn hình `scrHome` với thanh điều hướng `cmpSideBar`.
- **When** người dùng chọn lần lượt `Tickets`, `Knowledge`, `Admin`, `Dashboard` trên `cmpSideBar`.
- **Then** ứng dụng chuyển đúng tới `scrTicketList`, `scrKnowledge`, `scrAdmin`, `scrHome` với `ScreenTransition.None` và cập nhật `varCurrentModule` tương ứng.

## TC-02: Dashboard thích ứng theo Vai trò (`scrHome`)
- **Given** người dùng đang ở `scrHome`.
- **When** `varUserRole = "Employee"`.
- **Then** thẻ KPI hiển thị góc nhìn Nhân viên (*My Open Tickets*, *Waiting for Support*, *Resolved / Closed*, *Quick Create*) và danh sách Recent Tickets lọc theo `Author.Email = varCurrentUserEmail`.
- **When** `varUserRole` chuyển sang `"Tier1"`, `"Tier2"` hoặc `"Manager"`.
- **Then** thẻ KPI hiển thị góc nhìn đội IT (*Assigned to Me*, *Unassigned / Pending*, *SLA At Risk*, *SLA Breached*) mà không cần chuyển sang màn hình Dashboard khác.

## TC-03: Chuyển Tab SPA-like trên `scrTicketList` không dùng `Navigate()`
- **Given** người dùng đang ở `scrTicketList` với `varTicketView = "MyTickets"`.
- **When** người dùng bấm tab `Assigned to Me` → `Team Tickets` → `All Tickets`.
- **Then** ứng dụng chỉ cập nhật `varTicketView` (`"AssignedToMe"`, `"TeamTickets"`, `"AllTickets"`), giữ nguyên màn hình `scrTicketList`, và `galTickets` truy vấn Delegatable trên `'IT Support Ticket'` tương ứng từng view kết hợp bộ lọc Search (`StartsWith`), Status, Severity, Category.

## TC-04: Mở Chi tiết Ticket độc lập khỏi Gallery (`varSelectedTicket`)
- **Given** người dùng nhìn thấy một Ticket trong `galTickets` trên `scrTicketList` (hoặc Recent Tickets trên `scrHome`).
- **When** người dùng bấm mở Ticket đó.
- **Then** ứng dụng chạy `Set(varSelectedTicket, ThisItem); Set(varTicketDetailTab, "Overview"); Navigate(scrTicketDetail, ScreenTransition.None)` và mọi control trên `scrTicketDetail` chỉ đọc từ `varSelectedTicket` (không tham chiếu `galTickets.Selected`).

## TC-05: Chuyển 4 Container động trên `scrTicketDetail` không gọi `Navigate()`
- **Given** người dùng đang ở `scrTicketDetail` với `varTicketDetailTab = "Overview"`.
- **When** người dùng bấm lần lượt các tab `Overview`, `Assignment`, `SLA`, `Activity`.
- **Then** chỉ biến `varTicketDetailTab` thay đổi và duy nhất container tương ứng (`conOverview`, `conAssignment`, `conSLA`, `conActivity`) có `Visible = true`.

## TC-06: Tạo mới Ticket và chuyển thẳng sang `scrTicketDetail`
- **Given** người dùng đang ở `scrCreateTicket`.
- **When** người dùng điền đầy đủ Subject (`Title`), Category, Type, Severity, Location, Description và bấm Submit.
- **Then** bản ghi được `Patch` vào `'IT Support Ticket'` (bọc `IfError`), kết quả gán vào `varCreatedTicket` → `Set(varSelectedTicket, varCreatedTicket)` và điều hướng tới `scrTicketDetail` (`ScreenTransition.None`).

## TC-07: Kiểm soát quyền UI theo `varUserRole` trên `scrTicketDetail` & `scrAdmin`
- **Given** một Ticket đang mở trên `scrTicketDetail`.
- **When** `varUserRole = "Employee"`.
- **Then** nút Assign và Escalate bị ẩn/khóa, tab Admin Configuration ở chế độ chỉ xem.
- **When** `varUserRole = "Tier1"` hoặc `"Tier2"`.
- **Then** nút Assign và Escalate hiển thị và hoạt động.
- **When** `varUserRole = "Manager"`.
- **Then** nút Assign và toàn bộ cấu hình trên `scrAdmin` (`SLAMatrix`, `AssignmentRules`, `Categories`, `Configuration`) ở chế độ chỉnh sửa đầy đủ.

## TC-08: Quản trị cấu hình trên duy nhất 1 Screen `scrAdmin`
- **Given** người dùng mở `scrAdmin`.
- **When** người dùng chuyển giữa `SLA Matrix`, `Assignment Rules`, `Categories`, `Configuration`.
- **Then** chỉ biến `varAdminTab` thay đổi, hiển thị đúng container `conSLAMatrix`, `conAssignmentRules`, `conCategories`, `conConfiguration` và thao tác thêm/cập nhật trực tiếp trên các Collection cấu hình (`colSLAMatrix`, `colAssignmentRules`, `colCategories`, `colAppConfig`).
