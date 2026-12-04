# AGENTS.md — IT Help Desk Project

> **Vai trò của file này:** Cổng điều phối mỏng ở thư mục gốc giúp AI Agent nắm ngay **Luật tối thượng**, áp dụng quy trình **Superpowers**, và tra cứu đúng tài liệu trong `docs/` mà không làm tràn ngữ cảnh.

---

## 1. Luật tối thượng (Non-Negotiable Rules)

1. **Tách biệt vùng tài liệu và vùng Build:**
   - Mọi tài liệu kiến trúc, hợp đồng, đặc tả (`specs/`), kế hoạch (`plans/`) chỉ được đặt trong `docs/`.
   - Tuyệt đối **không** đặt file tài liệu `.md` hay thư mục tạm vào trong `product/ITHelpDeskSolution/src/` (trình đóng gói `pac solution pack` đọc toàn bộ `src/`).
2. **Tuân thủ Prefix & Không Hardcode:**
   - Mọi thành phần mới trong Solution bắt buộc mang prefix **`ithd_`** (Publisher `ITHelpDesk`, Option Value Prefix `36518`).
   - Nghiêm cấm hardcode URL SharePoint Site hoặc List GUID trong Power Automate Flow và Canvas App — bắt buộc liên kết qua Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`) và Connection Reference (`ithd_env_sharepoint_connector`).
3. **Đồng bộ an toàn trên Windows:**
   - Tránh chạy `pac solution sync` trực tiếp khi IDE đang mở các file trong `src/` (dễ gây lỗi khóa thư mục `being used by another process`). Luôn dùng quy trình `pac solution export` + `pac solution unpack --allowDelete --allowWrite --clobber` theo hướng dẫn tại `README.md`.
4. **Hiệu năng & Delegation trên SharePoint:**
   - Mọi truy vấn `Filter`, `LookUp`, `SortByColumns` trên SharePoint List trong Canvas App phải đảm bảo **Delegatable** (hỗ trợ >2.000 bản ghi).
5. **Quy trình Superpowers + Contract-First:**
   - Khi làm tính năng mới hoặc sửa đổi lớn, sử dụng quy trình `obra/superpowers`: `brainstorming` → `writing-plans` → `executing-plans` → `verification-before-completion`.
   - Trước khi sửa App/Flow/List, bắt buộc đối chiếu `docs/CONTRACTS.md` và cập nhật lại sau khi thay đổi cấu trúc dữ liệu.
6. **Kiểm tra công thức toàn bộ các màn hình (Zero Cross-Screen Regression):**
   - Sau **mọi** chỉnh sửa ở Component Library, `App.Formulas`/`App.OnStart`, biến toàn cục hoặc bất kỳ màn hình Canvas App nào, bắt buộc rà soát và kiểm chứng trên **toàn bộ các màn hình** (`compile_canvas`, `get_appchecker_errors`, `get_accessibility_errors`) đạt **0 lỗi** trước khi báo hoàn tất — chi tiết tại `.agents/rules/powerapps-canvas.md`.

---

## 2. Bảng chỉ đường cho AI Agent (Routing Map)

Chỉ đọc **đúng file cần thiết** cho tác vụ hiện tại (Progressive Disclosure):

| Khi bạn cần... | Đọc ngay file / dùng skill này |
| :--- | :--- |
| Hiểu kiến trúc Apps ↔ Component Library ↔ Flows ↔ SharePoint | `docs/ARCHITECTURE.md` |
| Tra cứu Schema SharePoint List, Env Vars, Connection Refs, Flow I/O | `docs/CONTRACTS.md` |
| Xem ngôn ngữ thiết kế UI tổng thể (Light/Dark, Tokens, Layout) | `DESIGN.md` |
| Xem các bản đặc tả & kế hoạch tính năng do Superpowers tạo | `docs/superpowers/specs/`, `docs/superpowers/plans/` |
| Xem các lệnh PAC CLI đồng bộ / đóng gói / import | `README.md` |
| Xem luật chi tiết cho Canvas App / Power Automate / ALM | `.agents/rules/powerapps-canvas.md`, `.agents/rules/power-automate.md`, `.agents/rules/alm-pac.md` |
| Lên ý tưởng, lập kế hoạch, debug, review, kiểm chứng | Skills `obra/superpowers` (`brainstorming`, `writing-plans`, `executing-plans`, `systematic-debugging`, `verification-before-completion`) |
| Làm việc chuyên sâu với Power Platform / Copilot Studio | Skills trong `.agents/skills/power-platform/` và `.agents/skills/` |

---

## 3. Vùng mã nguồn sản phẩm (`product/`)

- **Solution gốc:** `product/ITHelpDeskSolution/` (`UniqueName: ITHelpDeskSolution`, `Version: 1.0`).
- **Gói đóng gói Dataverse/Power Platform:** `product/ITHelpDeskSolution/src/`
- **Mã nguồn giải nén để theo dõi Git diff & Formula Fx:** `product/ITHelpDeskSolution/canvas-source/`
  - Canvas App chính: `ithd_ithelpdeskcanvasapp_49c5a` — theo dõi Power Fx tại `Other/Src/*.pa.yaml`
  - Component Library: `ithd_library_5732b` — theo dõi `cmpSideBar` tại `Other/Src/Components/cmpSideBar.pa.yaml`
