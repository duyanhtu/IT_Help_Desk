# Hợp đồng dữ liệu & Cấu hình — IT Help Desk

> **Nguồn sự thật (Source of Truth):** File này phản ánh schema thực tế được trích xuất từ `product/ITHelpDeskSolution/`. Cập nhật file này mỗi khi thay đổi cột SharePoint, Environment Variable, Connection Reference hoặc Flow I/O.

---

## 1. Environment Variables (`src/environmentvariabledefinitions/`)

| Schema Name | Display Name | Loại | Giá trị Dev hiện tại |
| :--- | :--- | :--- | :--- |
| `ithd_env_site` | `env_site` | Data Source (SharePoint Site) | `https://hptvn.sharepoint.com/teams/Research_Agent` |
| `ithd_env_it_support_ticket` | `env_it_support_ticket` | Data Source (SharePoint List) | `e2a18a27-1f16-4bfd-8c0a-7c3508334f30` |

## 2. Connection References

| Logical Name | Connector | Mục đích |
| :--- | :--- | :--- |
| `ithd_env_sharepoint_connector` | `shared_sharepointonline` | Kết nối SharePoint Online cho Power Automate Flows |

---

## 3. SharePoint List Schema: `IT Support Ticket`

Trích từ `canvas-source/ithd_ithelpdeskcanvasapp_49c5a/pkgs/TableDefinitions/IT Support Ticket.json`:

| Internal Name | Display Title | Kiểu dữ liệu | Ghi chú |
| :--- | :--- | :--- | :--- |
| `ID` | ID | `integer` | Khóa chính tự tăng SharePoint |
| `Title` | Title | `string` | Tiêu đề Ticket |
| `TicketID` | TicketID | `string` | Mã định danh Ticket |
| `Description` | Description | `string` | Mô tả chi tiết sự cố |
| `Location` | Location | `string` | Vị trí/văn phòng người yêu cầu |
| `Department` | Department | `string` | Phòng ban |
| `Category` | Category | `string` | Danh mục sự cố |
| `Severity` (`Severity#Id`) | Severity | `object` (Choice/Lookup) | Mức độ nghiêm trọng |
| `Status` (`Status#Id`) | Status | `object` (Choice/Lookup) | Trạng thái xử lý Ticket |
| `Author` (`Author#Claims`) | Created By | `object` (Person) | Người tạo Ticket |
| `AssignedTo` (`AssignedTo#Claims`) | AssignedTo | `object` (Person) | Kỹ thuật viên phụ trách chính |
| `SubAssignedTo` (`SubAssignedTo#Claims`) | SubAssignedTo | `object` (Person) | Người phối hợp hỗ trợ |
| `CreatedDate` | CreatedDate | `string` (DateTime) | Thời điểm tạo Ticket nghiệp vụ |
| `AIResolution` | AIResolution | `string` | Gợi ý xử lý từ AI |
| `Resolution` | Resolution | `string` | Nội dung giải pháp xử lý thực tế |
| `ResolutionResult` (`ResolutionResult#Id`) | ResolutionResult | `object` (Choice/Lookup) | Kết quả xử lý |
| `SLAStartAt` | SLA Start At | `string` (DateTime) | Thời điểm bắt đầu tính SLA |
| `AssignmentDueAt` | Assignment Due At | `string` (DateTime) | Hạn SLA phân công |
| `AssignedAt` | Assigned At | `string` (DateTime) | Thời điểm thực tế phân công |
| `AssignmentSLAStatus` (`AssignmentSLAStatus#Id`) | Assignment SLA Status | `object` (Choice/Lookup) | Trạng thái SLA phân công |
| `ResolutionDueAt` | Resolution Due At | `string` (DateTime) | Hạn SLA hoàn tất xử lý |
| `ResolvedAt` | Resolved At | `string` (DateTime) | Thời điểm hoàn tất thực tế |
| `ResolutionSLAStatus` (`ResolutionSLAStatus#Id`) | Resolution SLA Status | `object` (Choice/Lookup) | Trạng thái SLA hoàn tất |
| `Created` / `Modified` | Created / Modified | `string` (DateTime) | Metadata hệ thống SharePoint |
| `Editor` (`Editor#Claims`) | Modified By | `object` (Person) | Người chỉnh sửa gần nhất |

---

## 4. Power Automate Cloud Flows (`src/Workflows/`)

### `GetDetailITSupportTicket`
- **File**: `src/Workflows/GetDetailITSupportTicket-9D1F5EFE-62E9-F111-84EC-00224818F28B.json`
- **Connection Reference**: `ithd_env_sharepoint_connector` (`shared_sharepointonline`)
- **Trigger**: `When_an_item_is_created` (polling mỗi 3 phút trên `@parameters('env_site (ithd_env_site)')` / `@parameters('env_it_support_ticket (ithd_env_it_support_ticket)')`)
- **Actions hiện có**: `Compose` → `Compose_Item_JSON`

---

## 5. Mã nguồn Canvas App & Formula Fx (`.pa.yaml`)
- **Canvas App chính**: `product/ITHelpDeskSolution/canvas-source/ithd_ithelpdeskcanvasapp_49c5a/Other/Src/*.pa.yaml`
- **Component Library**: `product/ITHelpDeskSolution/canvas-source/ithd_library_5732b/Other/Src/Components/cmpSideBar.pa.yaml`
