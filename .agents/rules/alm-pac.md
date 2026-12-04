---
trigger: model_decision
description: Áp dụng khi export, unpack, pack, import Solution hoặc chạy lệnh pac CLI
---

# Quy tắc Quản lý vòng đời ALM (PAC CLI)

1. **Kiểm tra môi trường trước khi chạy lệnh:**
   - Luôn chạy `pac auth list` và xác nhận đúng Environment (Dev / UAT / Prod) trước khi `export`, `import` hoặc `deploy`.
   - Tuyệt đối không chạy lệnh đẩy/import trực tiếp lên môi trường Production nếu người dùng chưa xác nhận rõ ràng.
2. **An toàn thư mục đóng gói:**
   - Không tạo file `.md`, script tạm hoặc log bên trong `product/ITHelpDeskSolution/src/` vì `pac solution pack` sẽ đóng gói toàn bộ thư mục này.
3. **Đồng bộ trên Windows:**
   - Không dùng `pac solution sync` khi file trong `src/` đang mở; dùng `pac solution export` kết hợp `pac solution unpack --allowDelete --allowWrite --clobber`.
4. **Trước khi Pack:**
   - Luôn rà soát kiểm tra giải pháp (Solution Checker) và tăng số phiên bản trong `Solution.xml` nếu cần phát hành bản mới.
5. **An toàn đóng gói `.msapp` & đồng bộ Schema Component Library:**
   - `pac canvas pack --layout SourceCode` chỉ cập nhật `Src/*.pa.yaml` và `packed.json`, **không** tự cập nhật metadata cache của Component Library bên trong `.msapp` tiêu thụ (`References\Templates.json`, `Components\*.json`, `Controls\*.json -> Template.ComponentDefinitionInfo`, `checksum.json`). Thiếu đồng bộ metadata này sẽ gây lỗi hàng loạt `PA2108: Unknown property` khi mở Studio.
   - Ưu tiên cập nhật Component theo luồng chuẩn của Power Apps Studio (Publish Library → Update component trong App) hoặc Live Coauthoring; chỉ patch trực tiếp `.msapp` khi thật sự cần thiết.
   - **Cấm** nén lại `.msapp` bằng Python `zipfile` (chuyển đường dẫn `\` thành `/` gây lỗi `PA3002`); nếu bắt buộc chỉnh entry trong `.msapp`, dùng `.NET System.IO.Compression.ZipFile` (`Update` mode, giữ nguyên dấu `\` của Windows).
   - **Kiểm chứng roundtrip bắt buộc:** Sau mỗi lần pack hoặc patch `.msapp`, luôn chạy `pac canvas unpack` sang thư mục tạm và xác nhận **exit code `0`, 0 lỗi, 0 cảnh báo** trước khi `pac solution pack` / `import`.
   - Khi viết mã màu hex `#...` trong `.fx.yaml`, dùng YAML block scalar `|-` để tránh parser hiểu `#` là comment (`PA3003`).
6. **Bảo vệ phiên Power Apps Studio đang mở:**
   - Tuyệt đối không chạy `pac solution import --force-overwrite` khi người dùng đang mở App/Library trên Power Apps Studio hoặc đang có thay đổi chưa lưu/chưa publish trong phiên Live Coauthoring.
