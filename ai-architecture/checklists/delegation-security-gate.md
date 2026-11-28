# Cổng Kiểm Duyệt Delegation & Bảo Mật (`delegation-security-gate.md`)

Danh sách kiểm tra bắt buộc cho mọi màn hình và công thức Power Fx làm việc với SharePoint Online khi dữ liệu vượt mốc **2.000 bản ghi**.

---

## 1. Kiểm tra Delegation với SharePoint Online

### Các phép toán ĐƯỢC PHÉP dùng bên trong `Filter` / `LookUp` trên bảng lớn
- [ ] So sánh bằng `=` trên cột `Text`, `Number`, `DateTime`, `Choice.Value`, `Person.Email`.
- [ ] So sánh `>`, `>=`, `<`, `<=` trên cột `Number` và `DateTime` (ví dụ `ID`, `CreatedDate`, `ResolutionDueAt`).
- [ ] Tìm chuỗi đầu bằng hàm `StartsWith(ColumnName, txtSearch.Text)` trên cột `Text` (ví dụ `TicketID`, `Title`).
- [ ] Kết hợp điều kiện bằng `And` (`&&`) và `Or` (`||`).
- [ ] Sắp xếp bằng `Sort` / `SortByColumns` trên một cột đơn đã đánh Index (tránh sắp xếp trực tiếp trên cột phức hợp kiểu `Choice` hoặc `Person` nếu gây cảnh báo).

### Các mẫu CẤM dùng trực tiếp trên bảng SharePoint > 2.000 dòng
- [ ] **CẤM** dùng `Search(...)` hoặc toán tử `in` / `exactin` trực tiếp trên `'IT Support Ticket'` (hãy đổi sang `StartsWith` trên cột đã Index, hoặc lọc thu hẹp trước bằng điều kiện Delegatable về tập con nhỏ rồi mới tìm kiếm cục bộ).
- [ ] **CẤM** dùng phép khác `<>` hoặc `Not(...)` trực tiếp nếu kích hoạt cảnh báo Delegation trên SharePoint.
- [ ] **CẤM** gọi hàm biến đổi giá trị cột ở vế trái phép so sánh (ví dụ: `Lower(Title) = ...`, `Year(CreatedDate) = 2026`, `Text(ID) = ...`). Thay vào đó hãy tính sẵn giá trị cố định vào biến trước hoặc dùng khoảng ngày `CreatedDate >= dtpFrom && CreatedDate < dtpTo`.
- [ ] **CẤM** dùng `CountRows('IT Support Ticket')` hoặc `Collect(colAll, 'IT Support Ticket')` để tải toàn bộ bảng lớn về máy khách.
- [ ] Trong công thức lọc người dùng hiện tại: luôn lưu sẵn `Set(gblUserEmail, User().Email)` ở `App.OnStart` rồi viết `Filter('IT Support Ticket', Author.Email = gblUserEmail)` (tránh gọi hàm `User().Email` trực tiếp bên trong `Filter` gây cảnh báo non-delegable!).

---

## 2. Kiểm tra Chỉ mục SharePoint (Indexed Columns)
- [ ] Bất kỳ cột nào mới được đưa vào mệnh đề `Filter` hoặc `SortByColumns` đều đã được liệt kê trong `indexed_columns_required` của `contracts/sharepoint/sp-tickets.yaml` và đã bật Index trên SharePoint List Settings (tối đa 20 cột Index mỗi List).

---

## 3. Kiểm tra Phân quyền & An toàn Dữ liệu
- [ ] Đối chiếu quyền hiển thị nút bấm / chỉnh sửa trường dữ liệu trên màn hình khớp với `contracts/security-matrix.yaml`.
- [ ] Không chỉ dựa vào việc ẩn nút trên giao diện Canvas App cho các thao tác nhạy cảm: kiểm tra quyền List/Item trên SharePoint và xác thực điều kiện hợp lệ của trạng thái chuyển tiếp theo `contracts/state-machines.yaml`.
- [ ] Mọi lệnh `Patch` / `Remove` / gọi Flow đều có xử lý lỗi `IfError` và khóa chống bấm đúp (`locIsSubmitting`) để tránh sinh bản ghi trùng lặp.
