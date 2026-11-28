# Kiến Trúc Tổng Thể (System Architecture) — IT Help Desk

## 1. Sơ đồ kiến trúc thành phần

```mermaid
flowchart LR
    subgraph Users["Người dùng (M365)"]
        Req["Requester / Nhân viên"]
        Agent["IT Agent / IT Lead"]
    end

    subgraph PP["Power Platform Solution (ITHelpDeskSolution)"]
        direction TB
        App["Canvas App\nithd_ithelpdeskcanvasapp_49c5a"]
        Lib["Component Library\nithd_library_5732b\n(cmpSideBar...)"]
        FlowTrigger["Cloud Flow: Trigger\nGet Detail IT Support Ticket"]
        FlowSLA["Cloud Flows: SLA & Notifications\n(Planned)"]
        EnvVars["Environment Variables\nithd_env_site\nithd_env_it_support_ticket"]
        ConnRef["Connection Reference\nithd_env_sharepoint_connector"]
    end

    subgraph SPO["SharePoint Online Site"]
        ListTicket[("List: IT Support Ticket\n(43 Columns)")]
        ListConfig[("List: Categories & SLA Config\n(Planned)")]
    end

    Req --> App
    Agent --> App
    Lib -.->|"Cung cấp UI dùng chung"| App
    App -->|"Đọc/Ghi (Delegatable Patch/Filter)"| ConnRef
    EnvVars -.->|"Cấu hình động Site & List"| App
    EnvVars -.->|"Tham số runtime"| FlowTrigger
    ConnRef --> ListTicket
    ConnRef --> ListConfig
    ListTicket -->|"When an item is created"| FlowTrigger
    FlowSLA -->|"Quét hạn SLA định kỳ"| ListTicket
```

---

## 2. Phân lớp trách nhiệm (Layered Responsibilities)

### 2.1. Lớp Giao diện (Presentation Layer — Kiến Trúc Hybrid SPA-like)
- **Canvas App chính (`ithd_ithelpdeskcanvasapp_49c5a`):**
  - Tổ chức theo **Kiến trúc Hybrid 6 Screen** (`scrHome`, `scrTicketList`, `scrTicketDetail`, `scrCreateTicket`, `scrKnowledge`, `scrAdmin`): Screen đại diện cho Business Context lớn (`ScreenTransition.None`), chuyển Tab bên trong bằng State Variable + Container (`varTicketView`, `varTicketDetailTab`, `varAdminTab`).
  - Chuẩn hóa State Management (`varCurrentModule`, `varTicketView`, `varTicketDetailTab`, `varAdminTab`, `varCurrentUser`, `varUserRole`, `varSelectedTicket`, `varSelectedAssignment`, `varIsLoading`, `varShowDialog`, `varDialogType`, `varIsEditMode`).
  - Phân tách dữ liệu 2 tầng: **Master/Config** cache bằng `Concurrent(ClearCollect(...))` trong `App.OnStart` (`colSLAMatrix`, `colAssignmentRules`, `colCategories`, `colLocations`, `colSeverities`, `colAppConfig`, `colKnowledgeArticles`); **Transaction Data** (`'IT Support Ticket'`) truy vấn trực tiếp có Delegation.
  - Phiên bản khung hiển thị chuẩn: Tablet `1527 × 629`, hỗ trợ Coauthoring.
- **Component Library (`ithd_library_5732b`):**
  - Đóng gói các thành phần UI dùng chung xuyên suốt ứng dụng (hiện có `cmpSideBar` hỗ trợ thu gọn `70px ↔ 160px`, chuyển chế độ Light/Dark, render icon SVG động theo màu chủ đạo `#F5B82E`).

### 2.2. Lớp Tự động hóa & Xử lý Nền (Automation & Integration Layer)
- **Power Automate Cloud Flows (`src/Workflows/`):**
  - Đảm nhiệm các tác vụ bất đồng bộ không nên đặt ở phía client: sinh mã `TicketID` chuẩn, tính toán mốc `AssignmentDueAt` / `ResolutionDueAt` theo lịch làm việc, gọi mô hình AI điền gợi ý `AIResolution`, gửi thông báo Teams/Outlook và quét cảnh báo vi phạm SLA định kỳ.
  - Hiện có Flow **`Get Detail IT Support Ticket`** (`9d1f5efe-62e9-f111-84ec-00224818f28b`) lắng nghe sự kiện tạo mới Ticket và bóc tách dữ liệu JSON chi tiết của Item.

### 2.3. Lớp Lưu trữ Dữ liệu (Data Persistence Layer)
- **SharePoint Online Lists:**
  - Danh sách trung tâm **`IT Support Ticket`** lưu trữ toàn bộ thông tin vòng đời Ticket, người xử lý, mốc thời gian SLA và tệp đính kèm.
  - Các danh sách cấu hình phụ trợ (Danh mục & SLA) tách riêng để chuẩn hóa dữ liệu và hỗ trợ quản trị viên thay đổi linh hoạt.

### 2.4. Lớp Trừu tượng Hóa Môi trường (ALM & Configuration Layer)
- **Environment Variables:** `ithd_env_site` (loại Data Source `dataset`) và `ithd_env_it_support_ticket` (loại Data Source `table`, con của `ithd_env_site`).
- **Connection References:** `ithd_env_sharepoint_connector` (`shared_sharepointonline`) giúp tách biệt định nghĩa Flow khỏi tài khoản kết nối cụ thể trên từng môi trường.

---

## 3. Kiến trúc Quản lý Mã nguồn & Triển khai (ALM Flow)

```mermaid
sequenceDiagram
    participant Studio as Power Apps Studio / Automate (Cloud Dev)
    participant Local as Local Repo (product/ITHelpDeskSolution)
    participant AI as AI Agent (ai-architecture/)
    participant Git as GitHub Repository
    participant UAT as Cloud UAT / Production

    AI->>Local: Đọc Contracts & viết Spec/Test
    AI->>Studio: Chỉnh sửa UI qua Canvas Authoring MCP (.pa.yaml)
    Studio->>Local: pac solution export + unpack (src/) & pac canvas unpack (canvas-source/)
    AI->>Local: Chạy Pre-Pack Audit (kiểm tra URL cứng, Delegation, Version)
    Local->>Git: Commit src/ + canvas-source/ + ai-architecture/
    Local->>UAT: pac solution pack (.zip) + pac solution import (--settings-file)
```
