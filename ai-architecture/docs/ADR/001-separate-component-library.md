# ADR-001: Tách Component Library riêng (`ithd_library_5732b`) khỏi Canvas App chính

- **Trạng thái:** Đã phê duyệt (Accepted)
- **Ngày quyết định:** 2026-11-26
- **Thành phần liên quan:** `ithd_library_5732b`, `ithd_ithelpdeskcanvasapp_49c5a`

## 1. Bối cảnh
Hệ thống IT Help Desk có nhiều màn hình nghiệp vụ (Danh sách Ticket, Tạo Ticket, Hàng đợi xử lý IT, Báo cáo, Cấu hình) và tiềm năng mở rộng sang nhiều Canvas App chuyên biệt (ví dụ App cho Người dùng cuối và App quản trị). Nếu thiết kế thanh điều hướng (`Sidebar`), Header hay hộp thoại xác nhận trực tiếp trên từng màn hình sẽ dẫn đến nhân bản hàng trăm control, rất khó đồng bộ khi đổi bảng màu Sáng/Tối hoặc thêm mục menu mới.

## 2. Quyết định
Tách toàn bộ các thành phần khung giao diện dùng chung sang một **Canvas Component Library** độc lập trong cùng Solution với tên định danh **`ithd_library_5732b`** (bắt đầu với `cmpSideBar`).

## 3. Hệ quả
- **Tích cực:**
  - Cập nhật giao diện điều hướng, màu nhấn (`AccentColor`), chế độ Light/Dark tại một nơi duy nhất.
  - Giảm đáng kể số lượng control trên mỗi màn hình của Canvas App chính, cải thiện tốc độ tải và biên dịch.
  - Tái sử dụng ngay cho các Canvas App mở rộng trong tương lai thuộc cùng Solution.
- **Lưu ý vận hành:**
  - Mỗi khi sửa và Publish `ithd_library_5732b`, cần mở Canvas App chính (`ithd_ithelpdeskcanvasapp_49c5a`) bấm **Review / Update component library** rồi Publish lại App trước khi xuất Solution.
