---
version: "2.0"
name: ITHD-Enterprise-Linear-Cal-System
source_inspiration:
  - "VoltAgent/awesome-design-md: linear.app/DESIGN.md (Surface ladder, dark sidebar chrome, dense issue rows, hairline precision)"
  - "VoltAgent/awesome-design-md: cal/DESIGN.md (Soft neutral workspace #F8F9FA, crisp white cards, segmented pill tabs)"
  - "Microsoft Power Apps Fluent v9 / Create Apps from Figma UI Kit (Tablet 1527x629)"
description: >-
  An enterprise IT Help Desk interface combining Linear's high-craft dark navigation chrome (#0F1115)
  and dense, scannable issue-tracking tables with Cal.com's airy neutral workspace (#F8F9FA) and floating
  white surface cards (#FFFFFF) framed by 1px hairline borders (#E5E7EB). Chromatic energy is strictly
  disciplined: Indigo-Blue (#5E6AD2) drives primary workflow actions, HPT Gold (#F5B82E) marks brand identity
  and active navigation indicators, and semantic status pills use subtle tinted fills with crisp status dots.

colors:
  brand-primary: "#5E6AD2"
  brand-primary-hover: "#4F5BC0"
  brand-accent: "#F5B82E"
  ink-dark: "#111827"
  ink-body: "#374151"
  ink-muted: "#6B7280"
  ink-subtle: "#9CA3AF"
  canvas-workspace: "#F8F9FA"
  surface-card: "#FFFFFF"
  surface-subtle: "#F3F4F6"
  hairline: "#E5E7EB"
  hairline-soft: "#F1F5F9"
  sidebar-canvas: "#F5F6F8"
  sidebar-surface: "#FFFFFF"
  sidebar-hairline: "#E5E7EB"
  sidebar-ink: "#1E293B"
  sidebar-muted: "#64748B"
  sidebar-dark-canvas: "#171923"
  sidebar-dark-surface: "#262B3A"
  dark-workspace: "#0B0D11"
  dark-surface-card: "#14171F"
  dark-surface-subtle: "#181B22"
  dark-hairline: "#23262F"
  status-draft-bg: "#F3F4F6"
  status-draft-fg: "#4B5563"
  status-pending-bg: "#FEF3C7"
  status-pending-fg: "#B45309"
  status-assigned-bg: "#EEF2FF"
  status-assigned-fg: "#4338CA"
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
- **Primary Action (`#5E6AD2` Indigo-Blue) & Charcoal Action (`#111827`):** Chỉ xuất hiện trên CTA chính của màn hình (*Tạo Ticket mới*, *Gửi phê duyệt*, *Phê duyệt & Assign*, *Đóng Ticket*).

## 3. Typography Rules
- Sử dụng `Segoe UI` (runtime mặc định của Power Apps) / `Inter` (trên Figma).
- Tiêu đề màn hình (`20px Bold`, `letter-spacing: -0.4px`) và số liệu KPI (`26px Bold`, `letter-spacing: -0.6px`) dùng negative tracking tạo cảm giác hiện đại, sắc sảo.
- Tiêu đề cột bảng dùng chữ in hoa `11px Semi Bold` màu `#6B7280`, giãn chữ `+0.5px`.

## 4. Component Stylings (`ithd_library_5732b` & Power Apps Modern Controls)
- **`cmpSideBar` (Khớp 1-1 `ithd_library_5732b/cmpSideBar.fx.yaml`):** Rộng `160px` (Collapsed `70px`), cao `629px`, nền Light `#F5F6F8` (`RGBA(245, 246, 248, 1)`) / Dark `#171923` (`RGBA(23, 25, 35, 1)`):
  1. `Logo_Container` (`H: 36px`): Logo SVG **WESS** (chấm tròn `#F5B82E`, nét chéo xanh `#2563EB` + vàng `#F5B82E`, chữ `WESS` `#1E3A8A`).
  2. `HamburgerWrapper_Container` (`H: 38px`): Nút thu gọn/mở rộng `35 × 35px` bo góc `10px`.
  3. `MenuItems_Gallery` (`TemplateSize: 46px`): Gồm thanh dọc sát mép trái `conActiveLeftBar` (`4 × 28px`, màu `#F5B82E`) + thẻ `conMenuRowPill` (`140 × 38px`, bo góc `10px`, nền `#FFFFFF` khi Active / `#262B3A` ở Dark mode) + icon SVG `20 × 20px` + `lblMenuName` (`Font.Lato`, `#1E293B`).
  4. `ThemeToggleWrapper_Container`: Viên thuốc gạt Sáng/Tối `58 × 30px` (`#7B8AA0` Light / `#334155` Dark) kèm icon Mặt trời & Mặt trăng.
  5. `Profile_Container` (`H: 40px`): Avatar tròn `32 × 32px` (`#334155`) + họ tên `User().FullName`.
- **`cmpTopHeader`:** Cao `60px`, nền `#FFFFFF`, viền dưới `1px #E5E7EB`, bên trái gồm Breadcrumb + Tiêu đề, bên phải gồm phím tắt tìm kiếm `⌘K` + Role Pill.
- **`cmpWorkflowStepper`:** Thanh tiến trình 4 bước (`1. Tạo / Lưu tạm` → `2. IT Admin Duyệt` → `3. IT Xử lý` → `4. Hoàn tất`) đặt đầu các màn hình Form/Detail.
- **`ModernButton`:** Cao `36px`, bo góc `8px` (`rounded.md`), chữ `13px Semi Bold`.
- **`ModernTextInput` / `ModernDropdown`:** Cao `36px` (Multiline `80px`), nền `#FFFFFF` (Read-Only `#F3F4F6` viền đứt/nhạt), bo góc `8px`, viền `1px #E5E7EB`.
- **`StatusBadge`:** Dạng viên thuốc `border-radius: 9999px`, cao `24px`, có chấm tròn trạng thái `6px` đi kèm nhãn `11px Semi Bold`.

## 5. Layout Principles & Grid
- Khung chuẩn Power Apps Tablet: **`1527 × 629 px`**.
- Cột trái cố định `180px` (`cmpSideBar`), vùng chính rộng `1347px`, đệm lề ngang `28px`, khoảng cách giữa các khối `16px`.
- Màn hình xử lý chi tiết (IT Admin & IT Assigned) chia **2 cột bất đối xứng `760px : 510px`** (Trái: Thông tin Ticket chỉ đọc & tệp đính kèm; Phải: Khu vực quyết định, phân loại & hành động).

## 6. Depth & Elevation
- Ưu tiên **Hairline Borders (`1px solid #E5E7EB`)** kết hợp bóng đổ siêu nhẹ `0px 1px 2px rgba(16, 24, 40, 0.04)` trên `KPIStatCard` và `Card Container`.

## 7. Do's and Don'ts
- **DO:** Luôn có dòng tiêu đề cột (`Column Header`) phía trên danh sách Ticket và chấm màu mức độ ưu tiên (`Severity`).
- **DO:** Hiển thị rõ trạng thái **Read-Only** (nền `#F3F4F6` + nhãn khóa `🔒 Chỉ xem`) cho các trường mà vai trò hiện tại không được phép sửa (như màn hình **IT được Assign**).
- **DON'T:** Không dùng quá 1 nút màu nổi (Primary/Success) cạnh nhau nếu cùng mức ưu tiên; nút phụ (*Lưu tạm*, *Quay lại*) luôn dùng `Secondary` hoặc `Subtle`.
- **DON'T:** Không dùng nền xám đậm cho từng dòng dữ liệu bảng — giữ dòng trên nền `#FFFFFF` ngăn cách bằng đường kẻ mảnh `#F1F5F9` để dễ quét mắt như Linear.
