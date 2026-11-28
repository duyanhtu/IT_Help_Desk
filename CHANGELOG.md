# Changelog — ITHelpDeskSolution

Mọi thay đổi đáng chú ý của **ITHelpDeskSolution** đều được ghi nhận tại đây.
Số phiên bản khớp trực tiếp với thẻ `<Version>` trong `product/ITHelpDeskSolution/src/Other/Solution.xml`.

---

## [Unreleased]

### Added — Hệ Design Tokens tập trung & Admin Theme Config (F007 — 2026-11-28)
- Khai báo bộ biến Design Tokens dạng JSON tập trung trong `App.Formulas` (`fxThemeDefault`, `fxThemeDefaultJson`, `fxThemeSource`, `fxTheme`) và bảng màu động `gblPalette` trong `App.OnStart` cho **IT Help Desk Canvas App** (`ithd_ithelpdeskcanvasapp_49c5a`).
- Loại bỏ hơn 1.200 giá trị hardcode (`RGBA`, `Padding`, `LayoutGap`, `Size`, `FontWeight`, `Radius`, `BorderThickness`, `Height`, `Font`) trên toàn bộ 6 màn hình và đồng bộ `cmpSideBar` với `fxTheme` & `gblPalette`.
- Bổ sung tab **Design Tokens** trong `scrAdmin` gồm trình sửa mã màu Primary/Accent (có validate Hex), trình xem/sao chép JSON, nút xem thử tức thì, khôi phục mặc định, Live Preview và vị trí lưu lên SharePoint List `App Theme`.
- Cập nhật đồng bộ hợp đồng `design-tokens.yaml`, `sp-app-theme.yaml`, `sharepoint/_index.yaml`, `env-variables.yaml` (`ithd_env_app_theme`), `security-matrix.yaml`, đặc tả `F007-design-tokens-theme-config.md` và bộ kiểm thử chấp nhận tương ứng.

### Changed — Kiến trúc Hybrid SPA-like (2026-11-28)
- Tái cấu trúc toàn bộ **IT Help Desk Canvas App** (`ithd_ithelpdeskcanvasapp_49c5a`) theo **Kiến trúc Hybrid 6 Screen** (`scrHome`, `scrTicketList`, `scrTicketDetail`, `scrCreateTicket`, `scrKnowledge`, `scrAdmin`):
  - Chuẩn hóa State Management (`varCurrentModule`, `varTicketView`, `varTicketDetailTab`, `varAdminTab`, `varCurrentUser`, `varUserRole`, `varSelectedTicket`, `varSelectedAssignment`, `varIsLoading`, `varShowDialog`, `varDialogType`, `varIsEditMode`).
  - Phân tách dữ liệu 2 tầng: Master/Config cache bằng `Concurrent(ClearCollect(...))` và `App.Formulas`; Transaction Data (`'IT Support Ticket'`) truy vấn trực tiếp 100% Delegatable (0 App Checker issues).
  - Bố cục Shell thống nhất: `cmpSideBar` (`ithd_library_5732b`) bên trái + vùng nội dung chính bên phải với điều hướng `ScreenTransition.None`, chuyển tab SPA-like bằng State + Dynamic Container.
  - Bổ sung đặc tả `F002-hybrid-architecture.md` và Acceptance Tests BDD tương ứng.

### Added
- Khởi tạo kiến trúc **Spec-Driven AI Architecture** (`AGENTS.md`, `.agents/`, `ai-architecture/`) tách biệt hoàn toàn khỏi vùng build `product/ITHelpDeskSolution/`.
- Bổ sung bộ Hợp đồng chuẩn (`contracts/`), Đặc tả tính năng `F001-create-ticket`, Test cases BDD/Smoke, Skills tự động hóa và Checklists kiểm soát chất lượng.

---

## [1.0] - 2026-11-26

### Added
- **Solution & Publisher:** Khởi tạo `ITHelpDeskSolution` (`Version 1.0`) với Publisher `ITHelpDesk` (`ithd_`, Option Value Prefix `36518`).
- **Environment Variables:**
  - `ithd_env_site`: Biến môi trường lưu địa chỉ SharePoint Site (`dataset`).
  - `ithd_env_it_support_ticket`: Biến môi trường lưu định danh SharePoint List **IT Support Ticket** (`table`).
- **Connection References:**
  - `ithd_env_sharepoint_connector`: Connection Reference chuẩn cho SharePoint Online (`shared_sharepointonline`).
- **Component Library (`ithd_library_5732b`):**
  - Xây dựng component điều hướng dùng chung `cmpSideBar` hỗ trợ thu gọn/mở rộng (`CollapsedWidth`/`ExpandedWidth`), chuyển chế độ Sáng/Tối (`Light`/`Dark`) và danh sách menu SVG động.
- **Canvas App (`ithd_ithelpdeskcanvasapp_49c5a` — *IT Help Desk Canvas App*):**
  - Tích hợp `cmpSideBar` trên `Screen1`.
  - Kết nối Data Source SharePoint `IT Support Ticket` thông qua Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`).
  - Thêm nút `btnCreateTicket` (`ModernButton`) tạo mới bản ghi lên SharePoint List `IT Support Ticket` kèm xử lý lỗi `IfError` & thông báo `Notify`.
- **Cloud Flow (`Get Detail IT Support Ticket` — `{9d1f5efe-62e9-f111-84ec-00224818f28b}`):**
  - Trigger tự động khi có item mới tạo trên SharePoint List `IT Support Ticket` (`GetOnNewItems`).
  - Action `Compose` trích xuất `ID` và action `Compose_Item_JSON` trích xuất toàn bộ chi tiết JSON của Ticket vừa tạo.
