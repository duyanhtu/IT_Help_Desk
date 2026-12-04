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
