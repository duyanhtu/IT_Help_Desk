# F007 — Hệ Design Tokens Tập Trung (`App.Formulas` JSON + Admin Theme Config)

- **Mã Feature:** `F007`
- **Phân hệ:** `04-admin-portal`
- **Trạng thái:** `Implemented` (App.Formulas + 6 Screens + Admin Tab hoàn tất; SharePoint List `App Theme` sẵn sàng kết nối qua `ithd_env_app_theme`)
- **Hợp đồng liên quan:**
  - `ai-architecture/contracts/ui/design-tokens.yaml`
  - `ai-architecture/contracts/sharepoint/sp-app-theme.yaml`
  - `ai-architecture/contracts/env-variables.yaml` (`ithd_env_app_theme`)
  - `ai-architecture/contracts/security-matrix.yaml`

---

## 1. Bối cảnh & Mục tiêu
Trước F007, hơn 1.200 thuộc tính giao diện (màu `RGBA`, `Padding`, `LayoutGap`, `Size`, `FontWeight`, `Radius`, `BorderThickness`, `Height`) bị hardcode rải rác trên 6 màn hình và lặp lại công thức `If(gblAppColorMode = "dark", ...)` trên 240 lần.

F007 gom toàn bộ thông số giao diện vào một bộ biến chuẩn dạng JSON khai báo trong `App.Formulas`, cho phép:
1. Toàn bộ 6 màn hình và các component dùng chung (`cmpSideBar`) tự động kế thừa cùng một bộ token.
2. Admin có thể cấu hình lại 1 nơi (trong tab **Design Tokens** của `scrAdmin` hoặc trên SharePoint List **`App Theme`**) để toàn bộ App cập nhật đồng bộ mà không cần sửa từng control hay publish lại App.

---

## 2. Kiến trúc kỹ thuật

### 2.1. `App.Formulas` (`ithd_ithelpdeskcanvasapp_49c5a`)
- **`fxThemeDefault`**: Bản ghi dạng JSON-like chứa toàn bộ giá trị mặc định chuẩn (`meta`, `brand`, `font`, `weight`, `density`, `space`, `radius`, `border`, `size`, `comp`, `light`, `dark`).
- **`fxThemeDefaultJson`**: `JSON(fxThemeDefault, JSONFormat.IndentFour)` phục vụ xuất/khôi phục mặc định trong Admin Portal.
- **`fxThemeSource`**: `ParseJSON(...)` đọc bản ghi cấu hình JSON đang Active từ SharePoint List `'App Theme'` (`IsActive = true`). Khi chưa kết nối List, mặc định `ParseJSON("{}")`.
- **`fxTheme`**: Bản ghi có kiểu (strongly-typed) tính từ `fxThemeSource` với `Coalesce(..., fxThemeDefault.*)` đảm bảo App không bao giờ lỗi khi thiếu key JSON hoặc mất kết nối SharePoint. Hỗ trợ hệ số mật độ `density.scale` nhân tự động cho toàn bộ thang `Space`.

### 2.2. Biến bảng màu động `gblPalette`
Do giới hạn kiến trúc Power Fx (`App.Formulas` không được tham chiếu biến `Set()`), bảng màu Sáng/Tối được gán vào biến duy nhất `gblPalette` tại `App.OnStart`, `scrHome.OnVisible`, mọi sự kiện `OnThemeToggle` của `cmpSideBar`, và dropdown đổi chế độ màu trong `scrAdmin`:
```powerfx
Set(gblPalette, If(gblAppColorMode = "dark", fxTheme.Dark, fxTheme.Light))
```

### 2.3. Kết nối SharePoint List `App Theme` (1 dòng chuyển đổi)
Sau khi tạo SharePoint List **`App Theme`** trên `https://hptvn.sharepoint.com/teams/Research_Agent` và thêm vào Data Sources của App qua Environment Variable `ithd_env_app_theme`:
1. Đổi 1 dòng trong `App.Formulas`:
   ```powerfx
   fxThemeSource = ParseJSON(Coalesce(LookUp('App Theme', IsActive = true).TokensJson, "{}"));
   ```
2. Bật nút `btnAdmThmSaveSP` trong `scrAdmin` (tab `ThemeTokens`) chạy `IfError(Patch('App Theme', ...); Refresh('App Theme'); Set(gblPalette, If(gblAppColorMode = "dark", fxTheme.Dark, fxTheme.Light)), Notify(..., NotificationType.Error))`.

---

## 3. Tiêu chí nghiệm thu
1. Không còn công thức `If(gblAppColorMode = "dark", RGBA(...), RGBA(...))` hardcode trên 6 màn hình.
2. Toàn bộ control `ModernText`, `ModernButton`, `ModernTextInput`, `ModernDropdown`, `ModernCombobox` gắn `Font: =fxTheme.Font.Family`.
3. Toàn bộ `cmpSideBar` trên 6 màn hình nhận màu, độ rộng và tiêu đề thương hiệu từ `fxTheme` & `gblPalette`.
4. Tab **Design Tokens** trong `scrAdmin` hiển thị JSON chuẩn, cho phép xem thử Primary/Accent Hex (có validate Regex `#RRGGBB`), khôi phục mặc định và Live Preview.
5. `compile_canvas` đạt `Validation PASSED` và `get_appchecker_errors` trả về 0 lỗi.
