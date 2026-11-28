# Hiến Pháp Kỹ Thuật (Constitution) — IT Help Desk Solution

Tài liệu này quy định các **luật cứng bất biến** áp dụng cho toàn bộ thành viên và AI Agent tham gia dự án **IT Help Desk**. Mọi đặc tả, đoạn mã Power Fx, định nghĩa Flow hoặc cấu hình Solution vi phạm tài liệu này đều không được phép đóng gói đẩy lên Cloud.

---

## Điều 1: Bất khả xâm phạm cấu trúc Vùng Sản Phẩm (`product/`)
1. Thư mục `product/ITHelpDeskSolution/` tuân thủ chuẩn 100% của Microsoft Power Platform CLI (`pac solution`).
2. `product/ITHelpDeskSolution/src/` chỉ chứa các thành phần do Power Platform sinh ra (`CanvasApps/`, `Workflows/`, `environmentvariabledefinitions/`, `Other/`...). Tuyệt đối không tạo file `.md`, `.txt`, script hay thư mục nháp bên trong `src/`.
3. Thư mục tạm phục vụ phiên sửa trực tiếp qua Canvas Authoring MCP (ví dụ `canvas-authoring-work/*.pa.yaml`) chỉ dùng lúc coauthoring và phải được loại trừ trong `.gitignore` hoặc dọn sạch sau khi đã đồng bộ về `src/` và `canvas-source/`.

## Điều 2: Chuẩn hóa Publisher & Prefix `ithd_`
1. Toàn bộ thành phần thuộc Solution phải gắn với Publisher **`ITHelpDesk`**:
   - **Customization Prefix:** `ithd_`
   - **Option Value Prefix:** `36518`
2. Tuyệt đối không tạo thành phần mang prefix mặc định (`new_`, `cr..._`) trong `ITHelpDeskSolution`.

## Điều 3: Cấm tuyệt đối Hardcode thông số môi trường
1. **Không hardcode URL SharePoint Site** (ví dụ `https://hptvn.sharepoint.com/...`) hay **GUID của SharePoint List** trực tiếp trong logic Flow hoặc Data Source của Canvas App.
2. Mọi kết nối tới SharePoint bắt buộc tham chiếu qua:
   - Environment Variable cho Site (`dataset`): `ithd_env_site`
   - Environment Variable cho từng List (`table`): ví dụ `ithd_env_it_support_ticket`
   - Connection Reference dùng chung: `ithd_env_sharepoint_connector`
3. Trong Power Automate Flow, luôn dùng hành động chuẩn `OpenApiConnection` gắn với `connectionReferenceLogicalName` (không dùng kết nối cá nhân nhúng trực tiếp).

## Điều 4: Luật Delegation & Hiệu năng với SharePoint Online
1. Coi mọi bảng giao dịch chính (đặc biệt `IT Support Ticket`) luôn có quy mô **> 2.000 bản ghi** trong thực tế vận hành.
2. Trong Canvas App:
   - Nghiêm cấm để lại cảnh báo **Delegation Warning** trên các câu lệnh `Filter`, `LookUp`, `Sort`, `SortByColumns` truy vấn trực tiếp SharePoint List.
   - Không dùng các hàm không hỗ trợ Delegation trên SharePoint (`Search`, `In`, `Lower`, `Len`, phép toán ngày tháng phức tạp bên trong `Filter`) trực tiếp lên cột chưa tiền xử lý.
   - Các cột dùng để lọc/sắp xếp thường xuyên (`TicketID`, `Status`, `Severity`, `AssignedTo`, `Author`, `Department`, `Category`, `CreatedDate`) bắt buộc đăng ký **Indexed Column** trên SharePoint List.
3. Xử lý lỗi bắt buộc: Mọi thao tác ghi dữ liệu (`Patch`, `Remove`, gọi Flow) từ Canvas App phải bọc trong `IfError(...)` và phản hồi rõ ràng qua `Notify(...)`.

## Điều 5: Nhất quán Giao diện & Tái sử dụng Component Library
1. Mọi thành phần khung bố cục dùng chung (như `cmpSideBar`, Header, Dialog xác nhận) phải đặt trong Component Library **`ithd_library_5732b`**, không copy-paste control thủ công sang từng màn hình.
2. Mọi màn hình trong Canvas App phải tôn trọng hệ màu Sáng/Tối (`Light` / `Dark`) và bộ thông số trong `ai-architecture/contracts/ui/design-tokens.yaml`.
3. Không tự ý đổi tên (rename) các Control hoặc Output Property đã được tham chiếu chéo giữa các màn hình/component nếu chưa đánh giá phạm vi ảnh hưởng.

## Điều 6: Quy tắc Đồng bộ Hai chiều (Cloud ↔ Local)
1. **Trên Windows:** Khi kéo cập nhật từ Cloud về máy lúc đang mở IDE, luôn dùng quy trình `pac solution export` (Unmanaged + Managed) → `pac solution unpack --packagetype Both --allowDelete --allowWrite --clobber` → `pac canvas unpack --overwrite` để tránh lỗi khóa thư mục `src/` của `pac solution sync`.
2. Luôn giữ `src/CanvasApps/*.msapp` và `canvas-source/*` đồng bộ 1-1 trước khi commit lên Git.
3. Khi sửa Cloud Flow: đảm bảo trạng thái Flow sau khi import Solution lên môi trường đích vẫn ở trạng thái **Turned On (Active)**.

## Điều 7: Quy trình Phát triển Dẫn dắt bởi Đặc tả (Contract & Spec Driven)
Thứ tự thực hiện bắt buộc cho mọi tính năng mới:
1. Tra cứu & cập nhật **Contracts** (`ai-architecture/contracts/`).
2. Viết **Feature Spec** (`ai-architecture/specs/`) và **Acceptance Test** (`ai-architecture/tests/acceptance/`).
3. Thực thi trên Canvas App / Component Library / Power Automate Flow.
4. Rà soát qua **Checklists** (`pre-pack-gate.md`, `delegation-security-gate.md`) và cập nhật `component-registry.yaml` + `CHANGELOG.md`.
