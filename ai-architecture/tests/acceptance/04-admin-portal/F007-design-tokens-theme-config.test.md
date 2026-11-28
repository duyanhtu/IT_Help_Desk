# Acceptance Tests — F007: Hệ Design Tokens Tập Trung & Admin Theme Config

## TC-F007-01: Khởi động App áp dụng đầy đủ token mặc định (Fallback an toàn)
- **Given** SharePoint List `App Theme` chưa có dòng nào Active (hoặc chưa kết nối)
- **When** Người dùng mở Canvas App (`scrHome`)
- **Then** `fxTheme` trả về đầy đủ giá trị từ `fxThemeDefault`, `gblPalette` khớp chế độ Light (`#F8F9FA`, `#FFFFFF`, `#5E6AD2`), không có lỗi công thức trên bất kỳ màn hình nào.

## TC-F007-02: Chuyển đổi Light / Dark Mode đồng bộ toàn App
- **Given** Người dùng đang ở bất kỳ màn hình nào trong 6 màn hình
- **When** Người dùng bật nút chuyển Dark Mode trên `cmpSideBar` hoặc dropdown trong `scrAdmin`
- **Then** `gblAppColorMode` chuyển thành `"dark"`, `gblPalette` chuyển sang `fxTheme.Dark` (`#0B0D11`, `#181B22`, `#23262F`), toàn bộ màn hình và `cmpSideBar` đổi màu tức thì.

## TC-F007-03: Admin xem thử màu Primary / Accent & Validation Hex
- **Given** Người dùng mở `scrAdmin` → tab `Design Tokens`
- **When** Admin nhập Primary Hex `#2563EB` và Accent Hex `#10B981`, sau đó bấm **Áp dụng xem thử**
- **Then** `gblPalette.Primary` và `gblPalette.Accent` cập nhật ngay lập tức trên Live Preview, nút CTA và thanh nhấn của `cmpSideBar`.
- **When** Admin nhập chuỗi không hợp lệ (VD: `blue` hoặc `#123`) rồi bấm **Áp dụng xem thử**
- **Then** Hệ thống hiển thị `Notify` lỗi và không làm hỏng `gblPalette`.

## TC-F007-04: Khôi phục mặc định
- **Given** Admin đã chỉnh màu xem thử trên `scrAdmin` → tab `Design Tokens`
- **When** Admin bấm **Khôi phục mặc định**
- **Then** `gblPalette` trở về `fxTheme.Light` / `fxTheme.Dark` gốc và ô JSON trở về `fxThemeDefaultJson`.

## TC-F007-05: Admin lưu cấu hình JSON lên SharePoint `App Theme` (sau khi kết nối List)
- **Given** SharePoint List `App Theme` đã được tạo và kết nối qua `ithd_env_app_theme`
- **When** Admin cập nhật `TokensJson` với `density.scale: 0.85` và `radius.card: 8` rồi lưu & `Refresh('App Theme')`
- **Then** `fxTheme` tự động tính lại, toàn bộ padding, gap và bo góc thẻ trên tất cả 6 màn hình cập nhật đồng bộ mà không cần publish lại App.
