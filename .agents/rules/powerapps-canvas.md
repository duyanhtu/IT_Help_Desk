---
trigger: glob
glob: "**/*.pa.yaml,**/*.fx.yaml"
description: Quy chuẩn Power Fx, Delegation SharePoint, Component Library, Accessibility và cổng kiểm tra App Checker toàn bộ màn hình cho Canvas App
---

# Quy tắc Canvas App (IT Help Desk)

1. **Delegation trên SharePoint (bắt buộc):**
   - Với `Filter`, `LookUp`, `SortByColumns` trên SharePoint List, chỉ dùng toán tử/hàm delegatable (`=`, `StartsWith`, `And`, `Or`).
   - Tránh dùng `in`, `Search()`, `IsBlank()` lồng phức tạp trên cột không hỗ trợ delegation; nếu cần lọc tập nhỏ đã được thu hẹp trước, dùng `With()`.
2. **Đặt tên & Biến:**
   - Control dùng prefix chuẩn (`lbl`, `btn`, `gal`, `txt`, `dd`, `cmp`).
   - Hạn chế lạm dụng biến toàn cục `Set()`; ưu tiên `UpdateContext()` cho biến cục bộ trong màn hình và `With()` cho tính toán tạm.
3. **UI & Design Tokens:**
   - Không hardcode mã màu hex rải rác; tham chiếu màu, spacing, radius theo `DESIGN.md` và Component Library (`ithd_library_5732b`).
4. **Không hardcode dữ liệu môi trường:**
   - Không ghi cứng URL SharePoint hoặc List GUID trong công thức.
5. **Cổng kiểm tra toàn bộ các màn hình trước khi báo hoàn tất (bắt buộc):**
   - Sau **mọi** thay đổi ở Component Library (`ithd_library_5732b`), `App.pa.yaml` (`App.Formulas` / `App.OnStart`), biến toàn cục (`Set()`), hoặc bất kỳ màn hình nào: **tuyệt đối không chỉ kiểm tra riêng file vừa sửa**.
   - Phải rà soát công thức trên **tất cả các màn hình** (đặc biệt mọi instance của Component và mọi nơi dùng biến toàn cục liên quan) và chạy đủ 3 bước kiểm chứng qua Canvas Authoring MCP (hoặc App Checker):
     1. `compile_canvas` → **0 lỗi Formula** trên toàn bộ màn hình + `App.pa.yaml`.
     2. `get_appchecker_errors` → **0 lỗi Performance / Runtime / UnusedVariables** (lưu ý: cảnh báo `UnusedVariables` thường là hệ quả dây chuyền khi một biến toàn cục bị nhiễm `Error` từ màn hình khác).
     3. `get_accessibility_errors` → **0 lỗi Accessibility** trên cả màn hình Canvas App lẫn Component trong Library.
6. **An toàn kiểu dữ liệu cho Component Library & Event (`On*`):**
   - Trong Event property của Canvas Component (ví dụ `OnMenuSelect`, `OnExpandToggle`), **không** tham chiếu `Self.<RecordOutput>.<Field>` nếu Output là `Record` chưa định kiểu cứng hoặc chứa cột kiểu `Screen` — sau khi cập nhật Library trong Studio dễ lỗi `Name isn't valid`, làm nhiễm `Error` vào biến toàn cục (như `varCurrentModule`) và kéo lỗi `Incompatible type` dây chuyền sang toàn bộ màn hình.
   - Luôn đọc Output kiểu nguyên thủy đã định kiểu cứng (`Number` như `Self.SelectedMenuID`, `Text`, `Boolean`, `Screen`) rồi tra cứu bản ghi tại App tiêu thụ bằng `Coalesce(LookUp(fxNavigation, MenuID = Self.SelectedMenuID).MenuName, "...")`.
   - Khi thêm/đổi tên/xóa Custom Property của Component Library, bắt buộc rà soát và cập nhật đồng bộ trên **toàn bộ các màn hình** đang nhúng component đó.
7. **Kiểm tra Schema Modern Control (Fluent v9) trước khi dùng `Self.<Prop>`:**
   - Trước khi viết `Self.<Property>` trên Modern control (`ModernText`, `ModernPersona`, `ModernButton`, ...), kiểm tra qua `describe_control` để xác nhận thuộc tính đó hỗ trợ **Output** trên `Self` (ví dụ: `ModernPersona.Name` là **Input-only**, không dùng được `Self.Name` — phải dùng `Coalesce(User().FullName, "User profile")`).
8. **Chuẩn Accessibility tối thiểu ngay khi tạo/sửa Control & Component:**
   - `ModernText` hiển thị văn bản: luôn khai báo `AccessibleLabel: =Self.Text` (hoặc mô tả rõ nghĩa).
   - `ModernPersona`, `Image` tương tác, `Gallery`: luôn khai báo `AccessibleLabel` có nghĩa.
   - Control/Component tương tác bàn phím: đặt `TabIndex: =0`; mọi classic `Label`/`Button` có thể nhận focus bắt buộc có `FocusedBorderThickness >= 1` và `FocusedBorderColor`.
