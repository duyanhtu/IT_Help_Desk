# AGENTS.md — IT Help Desk Project

> **Vai trò của file này:** Cổng điều phối mỏng ở thư mục gốc giúp AI Agent nắm ngay **Luật tối thượng** và tra cứu đúng tài liệu trong `ai-architecture/` mà không làm tràn ngữ cảnh (token context).

---

## 1. Luật tối thượng (Non-Negotiable Rules)

1. **Tách biệt vùng AI và vùng Build:**
   - Mọi tài liệu kiến trúc, đặc tả, test case, checklist chỉ được đặt trong `ai-architecture/`.
   - Tuyệt đối **không** đặt file tài liệu `.md` hay thư mục tạm vào trong `product/ITHelpDeskSolution/src/` (trình đóng gói `pac solution pack` đọc toàn bộ `src/`).
2. **Tuân thủ Prefix & Không Hardcode:**
   - Mọi thành phần mới trong Solution bắt buộc mang prefix **`ithd_`** (Publisher `ITHelpDesk`, Option Value Prefix `36518`).
   - Nghiêm cấm hardcode URL SharePoint Site hoặc List GUID trong Power Automate Flow và Canvas App — bắt buộc liên kết qua Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`) và Connection Reference (`ithd_env_sharepoint_connector`).
3. **Đồng bộ an toàn trên Windows:**
   - Tránh chạy `pac solution sync` trực tiếp khi IDE đang mở các file trong `src/` (dễ gây lỗi khóa thư mục `being used by another process` làm mất `Solution.xml`). Luôn dùng quy trình trong skill **`ithd-sync-solution`** (`pac solution export` + `pac solution unpack --allowDelete --allowWrite --clobber`).
4. **Hiệu năng & Delegation trên SharePoint:**
   - Mọi truy vấn `Filter`, `LookUp`, `SortByColumns` trên SharePoint List trong Canvas App phải đảm bảo **Delegatable** (hỗ trợ >2.000 bản ghi), đối chiếu với `ai-architecture/checklists/delegation-security-gate.md`.
5. **Làm việc theo Hợp đồng (Contract-First & Spec-Driven):**
   - Trước khi sửa App/Flow/List, bắt buộc đọc đúng file hợp đồng liên quan trong `ai-architecture/contracts/`. Sau khi hoàn thành thay đổi cấu trúc, phải cập nhật lại Contract và `component-registry.yaml`.

---

## 2. Bảng chỉ đường cho AI Agent (Routing Map)

Chỉ đọc **đúng file cần thiết** cho tác vụ hiện tại (Progressive Disclosure):

| Khi bạn cần... | Đọc ngay file này |
| :--- | :--- |
| Kiểm tra hiến pháp kỹ thuật & luật bất biến của dự án | `ai-architecture/constitution.md` |
| Hiểu bài toán nghiệp vụ, vai trò người dùng & phạm vi | `ai-architecture/docs/PRD.md` |
| Hiểu kiến trúc kết nối Apps ↔ Component Library ↔ Flows ↔ SharePoint | `ai-architecture/docs/ARCHITECTURE.md` |
| Xem lộ trình triển khai theo từng giai đoạn (Phase) | `ai-architecture/docs/DEVELOPMENT_PLAN.md` |
| Tra cứu lý do các quyết định kiến trúc quan trọng | `ai-architecture/docs/ADR/` |
| Tra cứu danh bạ toàn bộ thành phần trong Solution | `ai-architecture/contracts/component-registry.yaml` |
| Đặt tên biến Power Fx, Control, Flow, Cột SharePoint | `ai-architecture/contracts/naming-convention.md` |
| Tra cứu Environment Variables & Connection References | `ai-architecture/contracts/env-variables.yaml`, `ai-architecture/contracts/connection-refs.yaml` |
| Kiểm tra phân quyền hoặc vòng đời trạng thái Ticket/SLA | `ai-architecture/contracts/security-matrix.yaml`, `ai-architecture/contracts/state-machines.yaml` |
| Xem schema các bảng SharePoint List (`IT Support Ticket`, SLA...) | `ai-architecture/contracts/sharepoint/_index.yaml` |
| Xem hợp đồng Input/Output/Trigger của Power Automate Flows | `ai-architecture/contracts/flows/_index.yaml` |
| Xem ngôn ngữ thiết kế tổng thể chuẩn Awesome-Design-MD (Linear/Cal + Power Apps) | `DESIGN.md` |
| Xem Design Tokens (Light/Dark) & Component Library (`cmpSideBar`) | `ai-architecture/contracts/ui/design-tokens.yaml`, `ai-architecture/contracts/ui/component-library.yaml` |
| Lên đặc tả tính năng mới hoặc xem tiến độ tính năng | `ai-architecture/specs/_index.md` |
| Viết/kiểm tra Acceptance Test (BDD) hoặc Smoke Test sau deploy | `ai-architecture/tests/` |
| Đồng bộ Solution, phát triển tính năng chuẩn, hoặc kiểm tra trước khi Pack | Kích hoạt Skills: `ithd-sync-solution`, `ithd-feature-workflow`, `ithd-prepack-audit` |
| Duyệt cổng chất lượng trước khi đóng gói `.zip` đẩy lên Cloud | `ai-architecture/checklists/pre-pack-gate.md`, `ai-architecture/checklists/delegation-security-gate.md` |

---

## 3. Vùng mã nguồn sản phẩm (`product/`)

- **Solution gốc:** `product/ITHelpDeskSolution/` (`UniqueName: ITHelpDeskSolution`, `Version: 1.0`).
- **Gói đóng gói Dataverse/Power Platform:** `product/ITHelpDeskSolution/src/`
- **Mã nguồn giải nén để theo dõi Git diff:** `product/ITHelpDeskSolution/canvas-source/`
  - Canvas App chính: `ithd_ithelpdeskcanvasapp_49c5a` (*IT Help Desk Canvas App*)
  - Component Library: `ithd_library_5732b` (*IT Help Desk Component Library* — chứa `cmpSideBar`)
