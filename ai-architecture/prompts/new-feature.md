# Mẫu Giao Việc Tính Năng Mới (`new-feature.md`)

Sao chép khung dưới đây khi giao việc cho AI Agent để Agent bám sát kiến trúc `ai-architecture/` nhanh và chính xác nhất:

```markdown
### Goal (Mục tiêu cần làm)
[Mô tả ngắn gọn 1–3 câu tính năng hoặc màn hình muốn xây dựng. Ví dụ: Tạo màn hình Danh sách Ticket của tôi (scrMyTickets) hiển thị các Ticket do người dùng hiện tại tạo, có lọc theo Status và ô tìm kiếm theo TicketID.]

### Context (Ngữ cảnh & Thiết kế)
- Vai trò sử dụng: [Requester / IT Agent / IT Lead / Admin]
- Thiết kế tham chiếu: [Link Figma nếu có, hoặc dùng chuẩn design-tokens.yaml + cmpSideBar]
- Dữ liệu liên quan: [IT Support Ticket / IT Categories SLA / Flow nào liên quan]

### Constraints (Ràng buộc bắt buộc)
- Tuân thủ `AGENTS.md`, `ai-architecture/constitution.md` và quy trình `ithd-feature-workflow`.
- Đảm bảo 100% truy vấn SharePoint không bị cảnh báo Delegation (>2.000 dòng).
- Dùng các Environment Variables và Connection References sẵn có (`ithd_env_*`), không hardcode URL/GUID.
- Tôn trọng chế độ Light/Dark của `cmpSideBar`.

### Definition of Done (Tiêu chí hoàn thành)
- [ ] Có/cập nhật Spec tại `ai-architecture/specs/` và Test tại `ai-architecture/tests/acceptance/`.
- [ ] Biên dịch qua `compile_canvas` đạt `Validation PASSED` (hoặc JSON Flow hợp lệ).
- [ ] Rà soát đạt `checklists/delegation-security-gate.md`.
```
