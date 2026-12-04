---
version: "3.0"
name: ITHD-Enterprise-Cobalt-System
source_inspiration:
  - "HPT / WESS Brand Identity (Enterprise Cobalt Blue #2563EB + HPT Gold #F5B82E)"
  - "Taste-Skill Anti-Slop Enterprise System (No violet/lavender, single unified header, crisp hairline surfaces)"
  - "Microsoft Power Apps Fluent v9 (Compact 0.8x Density Scale)"
description: >-
  An enterprise IT Help Desk interface built on crisp Slate neutral surfaces (#F8FAFC workspace,
  #FFFFFF floating cards, 1px #E2E8F0 hairline borders) with disciplined chromatic roles:
  Enterprise Cobalt Blue (#2563EB) drives primary workflow actions, HPT Gold (#F5B82E) marks brand
  identity and active sidebar indicators, and semantic status pills pair tinted fills with status dots.

colors:
  brand-primary: "#2563EB"
  brand-primary-hover: "#1D4ED8"
  brand-primary-soft: "#EFF6FF"
  brand-accent: "#F5B82E"
  ink-dark: "#0F172A"
  ink-body: "#334155"
  ink-muted: "#64748B"
  ink-subtle: "#94A3B8"
  canvas-workspace: "#F8FAFC"
  surface-card: "#FFFFFF"
  surface-subtle: "#F1F5F9"
  hairline: "#E2E8F0"
  hairline-soft: "#F1F5F9"
  sidebar-canvas: "#F8FAFC"
  sidebar-surface: "#FFFFFF"
  sidebar-hairline: "#E2E8F0"
  sidebar-ink: "#1E293B"
  sidebar-muted: "#64748B"
  sidebar-dark-canvas: "#0E131D"
  sidebar-dark-surface: "#1E2638"
  dark-workspace: "#0B0E14"
  dark-surface-card: "#111622"
  dark-surface-subtle: "#161C2B"
  dark-hairline: "#1F293B"
  status-draft-bg: "#F1F5F9"
  status-draft-fg: "#475569"
  status-pending-bg: "#FEF3C7"
  status-pending-fg: "#B45309"
  status-assigned-bg: "#EFF6FF"
  status-assigned-fg: "#1D4ED8"
  status-success-bg: "#DCFCE7"
  status-success-fg: "#15803D"
  status-danger-bg: "#FEE2E2"
  status-danger-fg: "#B91C1C"

typography:
  page-title:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.4px
  section-title:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: -0.2px
  kpi-metric:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 26px
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: -0.6px
  body-md:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
  label-strong:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: 0px
  table-header:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: 0.5px
  badge-pill:
    fontFamily: "Segoe UI, Inter, sans-serif"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 1.0
    letterSpacing: 0px
  mono-id:
    fontFamily: "Consolas, JetBrains Mono, Inter, monospace"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.2

rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  pill: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 20px
  xl: 28px
---

# DESIGN.md — IT Help Desk Design System (Awesome-Design-MD Standard)

> Tài liệu này tuân theo chuẩn **[VoltAgent / Google Stitch `DESIGN.md`](https://github.com/VoltAgent/awesome-design-md)**: cung cấp nguồn sự thật thị giác cho AI Design & Power Apps Agents bên cạnh `AGENTS.md`.

## 1. Visual Theme & Atmosphere
- **Phong cách chủ đạo:** Kết hợp độ sắc nét kỹ thuật của **Linear** (thanh điều hướng tối `#0F1115`, bảng danh sách Ticket mật độ cao, viền mảnh `1px`) với không gian làm việc sáng thoáng của **Cal.com** (`#F8F9FA` workspace + thẻ trắng `#FFFFFF` nổi nhẹ).
- **Mật độ thông tin (Density):** Cao nhưng thoáng mắt — mỗi màn hình Tablet `1527 × 629` hiển thị trọn vẹn Thanh điều hướng + Top Header + Stepper/KPIs + Bảng/Form mà không cần cuộn thừa.

## 2. Color Palette & Roles
- **Dark Sidebar Chrome (`#0F1115` / `#181B22`):** Tách biệt rõ vùng điều hướng toàn cục (`cmpSideBar`) khỏi vùng nội dung nghiệp vụ, tôn nổi thanh nhấn vàng thương hiệu **HPT Gold (`#F5B82E`)**.
- **Workspace & Surface Ladder (`#F8F9FA` → `#FFFFFF` → `#F3F4F6`):** Phân tầng chiều sâu bằng độ sáng bề mặt kết hợp viền `1px solid #E5E7EB` thay vì đổ bóng đậm.
- **Primary Action (`#2563EB` Enterprise Cobalt Blue) & Charcoal Ink (`#0F172A`):** Chỉ xuất hiện trên CTA chính của màn hình (*+ Create Ticket*, *Tạo mới Ticket*, *Lưu định mức SLA*, *In Progress*). Tránh tím/lavender.

## 3. Typography Rules
- Sử dụng `Segoe UI` (runtime mặc định của Power Apps) / `Inter` (trên Figma).
- Tiêu đề màn hình (`20px Bold`, `letter-spacing: -0.4px`) và số liệu KPI (`26px Bold`, `letter-spacing: -0.6px`) dùng negative tracking tạo cảm giác hiện đại, sắc sảo.
- Tiêu đề cột bảng dùng chữ in hoa `11px Semi Bold` màu `#6B7280`, giãn chữ `+0.5px`.

## 4. Component Stylings (`ithd_library_5732b` & Power Apps Modern Controls)
- **`cmpSideBar` (Khớp 1-1 `ithd_library_5732b/cmpSideBar.pa.yaml` — kiến trúc I/O Tolu Victor + tỷ lệ compact -20%):** Rộng `128px` (Collapsed `56px`), cao `App.Height`, nền từ `fxPalette.NavBg` (`#F8FAFC` Light / `#0E131D` Dark), viền mảnh `1px` (`fxPalette.Border`):
  1. `Logo_Container` (`H: 28px`): Logo SVG **WESS** động theo `Logo_Expanded` / `Logo_Compact` (`fxPalette.LogoExpanded` / `fxPalette.LogoCompact`) với `LogoPadding_Per`.
  2. `HamburgerWrapper_Container` (`H: 30px`): Nút thu gọn/mở rộng `28 × 28px` bo góc `8px`, icon SVG dùng `BaseIconColor_Text`, hover/pressed theo `HoverFill` / `PressedFill`.
  3. `MenuItems_Gallery` (`TemplateSize: 36px`, `TemplatePadding: 0px`): Nguồn từ `MenuContent` (`fxNavigation` trong `App.Formulas`, schema `MenuID`, `MenuName`, `MenuIcon`, `MenuIcon_Selected`, `PageNav`). Item active có thanh dọc `conActiveLeftBar` sát mép trái `X: 0` (`3 × 22px`, bo góc phải `3px`, màu `SelectedIconColor` `#F5B82E`) + thẻ nổi `conMenuRowPill` (`30 × 30px` collapsed / `TemplateWidth - 16` expanded, bo góc `8px`, nền `SelectedIconBG` `#FFFFFF` Light / `#1E2638` Dark, viền `1px` `NavBorderColor`) + icon SVG duotone `16 × 16px` (`SelectedIconColor_Text` / `BaseIconColor_Text`) + `lblMenuName` (`Segoe UI 8.5pt`, `TextActiveColor` / `TextColor`) + nút phủ `btnMenuRowOverlay` đồng bộ bo góc `8px`.
  4. `ThemeToggleWrapper_Container`: Viên thuốc gạt Sáng/Tối tự động đổi hướng ngang/dọc (`48 × 24px` Expanded / `24 × 48px` Collapsed, viền `1.5px` `BaseIconColor`) gồm 2 nửa `conLightModeToggle` & `conDarkModeToggle` dùng token động `BaseIconColor` / `SelectedIconColor_Text`.
  5. `Profile_Container` (`H: 32px`): Avatar tròn `26 × 26px` viền `1.5px` `BaseIconColor` + họ tên `User().FullName` (`8pt Semibold`, `TextColor`).
- **`cmpTopHeader`:** Cao `60px`, nền `#FFFFFF`, viền dưới `1px #E5E7EB`, bên trái gồm Breadcrumb + Tiêu đề, bên phải gồm phím tắt tìm kiếm `⌘K` + Role Pill.
- **`cmpWorkflowStepper`:** Thanh tiến trình 4 bước (`1. Tạo / Lưu tạm` → `2. IT Admin Duyệt` → `3. IT Xử lý` → `4. Hoàn tất`) đặt đầu các màn hình Form/Detail.
- **`ModernButton`:** Cao `36px`, bo góc `8px` (`rounded.md`), chữ `13px Semi Bold`.
- **`ModernTextInput` / `ModernDropdown`:** Cao `36px` (Multiline `80px`), nền `#FFFFFF` (Read-Only `#F3F4F6` viền đứt/nhạt), bo góc `8px`, viền `1px #E5E7EB`.
- **`StatusBadge`:** Dạng viên thuốc `border-radius: 9999px`, cao `24px`, có chấm tròn trạng thái `6px` đi kèm nhãn `11px Semi Bold`.

## 5. Layout Principles & Grid
- Khung chuẩn Power Apps Tablet: **`1527 × 629 px`**.
- Cột trái linh hoạt `56px` (Collapsed mặc định) ↔ `128px` (Expanded, `cmpSideBar`), vùng chính tự giãn `Parent.Width - cmpSideBar.Width`, đệm lề ngang `24px`, khoảng cách giữa các khối `12–16px`.
- Màn hình xử lý chi tiết (IT Admin & IT Assigned) chia **2 cột bất đối xứng `760px : 510px`** (Trái: Thông tin Ticket chỉ đọc & tệp đính kèm; Phải: Khu vực quyết định, phân loại & hành động).

## 6. Depth & Elevation
- Ưu tiên **Hairline Borders (`1px solid #E5E7EB`)** kết hợp bóng đổ siêu nhẹ `0px 1px 2px rgba(16, 24, 40, 0.04)` trên `KPIStatCard` và `Card Container`.

## 7. Do's and Don'ts
- **DO:** Luôn có dòng tiêu đề cột (`Column Header`) phía trên danh sách Ticket và chấm màu mức độ ưu tiên (`Severity`).
- **DO:** Hiển thị rõ trạng thái **Read-Only** (nền `#F3F4F6` + nhãn khóa `🔒 Chỉ xem`) cho các trường mà vai trò hiện tại không được phép sửa (như màn hình **IT được Assign**).
- **DON'T:** Không dùng quá 1 nút màu nổi (Primary/Success) cạnh nhau nếu cùng mức ưu tiên; nút phụ (*Lưu tạm*, *Quay lại*) luôn dùng `Secondary` hoặc `Subtle`.
- **DON'T:** Không dùng nền xám đậm cho từng dòng dữ liệu bảng — giữ dòng trên nền `#FFFFFF` ngăn cách bằng đường kẻ mảnh `#F1F5F9` để dễ quét mắt như Linear.
