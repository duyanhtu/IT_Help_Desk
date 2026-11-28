# Kịch Bản Kiểm Thử Nhanh Sau Khi Import Solution (`post-import-smoke.md`)

Thực hiện ngay sau mỗi lần chạy `pac solution import` lên môi trường Dev / UAT / Production (thời gian ước tính: 5 phút).

---

## Bước 1: Kiểm tra cấu hình Môi trường & Kết nối
- [ ] Mở Solution `ITHelpDeskSolution` trên Power Apps Maker Portal của môi trường đích.
- [ ] Xác nhận Environment Variable `env_site` (`ithd_env_site`) đang trỏ đúng URL SharePoint Site của môi trường đích (không trỏ nhầm sang Site Dev khi đang ở UAT/Prod).
- [ ] Xác nhận Environment Variable `env_it_support_ticket` (`ithd_env_it_support_ticket`) trỏ đúng GUID của List `IT Support Ticket` trên Site đó.
- [ ] Xác nhận Connection Reference `env_sharepoint_connector` (`ithd_env_sharepoint_connector`) đang ở trạng thái **Connected** (xanh lá).

## Bước 2: Kiểm tra trạng thái Cloud Flows
- [ ] Kiểm tra toàn bộ Cloud Flows trong Solution (bao gồm `Get Detail IT Support Ticket`):
  - Đảm bảo trạng thái là **On** (lưu ý: quá trình import ghi đè đôi khi tắt tạm thời workflow cũ và thay thế bằng định nghĩa mới).
  - Nếu thấy trạng thái **Off**, bật lại (**Turn on**) và kiểm tra không có lỗi thiếu quyền Connection.

## Bước 3: Kiểm tra Component Library & Canvas App
- [ ] Mở **IT Help Desk Canvas App** ở chế độ Play (`Play` link).
- [ ] Xác nhận hộp thoại cấp quyền kết nối (Consent dialog) cho SharePoint hoạt động bình thường ở lần mở đầu tiên.
- [ ] Xác nhận thanh điều hướng `cmpSideBar` hiển thị đúng logo/menu, thu gọn/mở rộng mượt và chuyển đổi được giao diện Light/Dark.
- [ ] Bấm thử tạo 1 Ticket kiểm thử → xác nhận nhận được thông báo `Success`, bản ghi xuất hiện trên SharePoint List đích, và Cloud Flow chạy thành công (`Succeeded`).
- [ ] Xóa bản ghi kiểm thử (nếu thực hiện trên môi trường Production).
