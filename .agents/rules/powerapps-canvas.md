---
trigger: glob
glob: "**/*.pa.yaml,**/*.fx.yaml"
description: Quy chuẩn viết Power Fx, Delegation SharePoint và UI cho Canvas App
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
