# Mẫu Giao Việc Sửa Lỗi (`bug-fix.md`)

Sao chép khung dưới đây khi cần AI Agent chẩn đoán và khắc phục lỗi trên Canvas App, Component Library hoặc Cloud Flow:

```markdown
### Symptom (Triệu chứng lỗi)
[Mô tả lỗi gặp phải hoặc dán thông báo lỗi/ảnh chụp màn hình. Ví dụ: Bấm nút cập nhật trạng thái Ticket báo lỗi Network error when using Patch function, hoặc Flow Get Detail IT Support Ticket chạy Failed.]

### Repro Steps (Các bước tái hiện)
1. Mở màn hình / kích hoạt Flow: [...]
2. Thực hiện thao tác: [...]
3. Kết quả thực tế vs. Kết quả mong đợi: [...]

### Scope & Constraints (Phạm vi & Ràng buộc)
- Chỉ sửa đúng nguyên nhân gốc (Surgical fix), bảo toàn tên các Control và Property hiện hữu không liên quan.
- Đối chiếu schema thực tế trong `ai-architecture/contracts/` trước khi sửa công thức.
- Không phá vỡ quy tắc Delegation và Environment Variables trong `ai-architecture/constitution.md`.

### Definition of Done (Tiêu chí hoàn thành)
- [ ] Xác định và giải thích rõ nguyên nhân gốc (Root Cause).
- [ ] Sửa lỗi và xác nhận `compile_canvas` / kiểm tra cú pháp JSON thành công.
- [ ] Bổ sung kịch bản chống tái phát lỗi vào `ai-architecture/tests/` nếu cần thiết.
```
