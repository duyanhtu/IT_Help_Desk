# Cổng Kiểm Duyệt Trước Khi Đóng Gói & Import (`pre-pack-gate.md`)

Bắt buộc kiểm tra đầy đủ danh sách này trước mỗi lần đóng gói `ITHelpDeskSolution.zip` để triển khai hoặc phát hành phiên bản mới.

---

## 1. Đồng bộ Mã nguồn & Phiên bản
- [ ] Nếu sửa trên Power Apps Studio: đã bấm **Save** & **Publish**, và đã kéo bản mới nhất về `src/` + `canvas-source/` (theo skill `ithd-sync-solution`).
- [ ] Nếu sửa trực tiếp file trong `canvas-source/`: đã chạy `pac canvas pack` để đóng gói ngược vào file `*_DocumentUri.msapp` trong `src/CanvasApps/`.
- [ ] Nếu phát hành bản Release mới sang UAT/Prod: đã tăng số `<Version>` trong `product/ITHelpDeskSolution/src/Other/Solution.xml` và ghi nhận tương ứng vào `CHANGELOG.md`.
- [ ] Không có file rác, file nháp hoặc thư mục `canvas-authoring-work/` nằm lẫn bên trong `product/ITHelpDeskSolution/src/`.

## 2. Cấu hình Môi trường & Tính Di động (ALM Portability)
- [ ] Trong `canvas-source/*/Connections/Connections.json`: mọi kết nối SharePoint đều có `datasetOverride` (`ithd_env_site`) và `tableNameOverride` (`ithd_env_it_support_ticket`).
- [ ] Trong `src/Workflows/*.json`: mọi tham số `dataset` và `table` đều đọc từ `@parameters('...')` thay vì chuỗi URL/GUID tĩnh.
- [ ] Toàn bộ thành phần mới đều mang đúng prefix `ithd_`.

## 3. Kiểm tra Chất lượng Kỹ thuật (AppChecker & Flow Validation)
- [ ] Canvas App không còn lỗi biên dịch (`compile_canvas` báo `Validation PASSED`, không có lỗi đỏ trên App Checker / SARIF).
- [ ] Toàn bộ file JSON của Cloud Flows trong `src/Workflows/` hợp lệ về cú pháp và sử dụng đúng `OpenApiConnection`.
- [ ] Đã vượt qua toàn bộ tiêu chí trong [`delegation-security-gate.md`](./delegation-security-gate.md).

## 4. Hậu kiểm Sau Import
- [ ] Thực hiện đầy đủ kịch bản [`tests/smoke/post-import-smoke.md`](../tests/smoke/post-import-smoke.md) trên môi trường đích.
