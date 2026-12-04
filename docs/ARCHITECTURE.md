# Kiến trúc hệ thống — IT Help Desk (Power Platform + SharePoint Online)

## 1. Tổng quan giải pháp
- **Solution**: `ITHelpDeskSolution` (`IT Help Desk Solution`, Version `1.0`)
- **Publisher / Prefix**: `ITHelpDesk` / `ithd_` (Option Value Prefix: `36518`)
- **Môi trường Dev**: `Tu, Tran Duy Anh` (`https://org06d97c83.crm5.dynamics.com/`)
- **Nền tảng**: Power Apps Canvas App + Component Library + Power Automate Cloud Flows + SharePoint Online.

---

## 2. Thành phần trong Solution (`product/ITHelpDeskSolution/`)

```text
ITHelpDeskSolution
├── Canvas App chính: ithd_ithelpdeskcanvasapp_49c5a ("IT Help Desk Canvas App")
│   ├── App.pa.yaml                # Biến toàn cục, khởi tạo phiên, theme/tokens
│   ├── scrHome.pa.yaml            # Trang chủ / tổng quan nhanh
│   ├── scrCreateTicket.pa.yaml    # Tạo yêu cầu hỗ trợ mới
│   ├── scrTicketList.pa.yaml      # Danh sách & bộ lọc Ticket
│   ├── scrTicketDetail.pa.yaml    # Chi tiết Ticket, phân công & xử lý
│   ├── scrKnowledge.pa.yaml       # Cơ sở tri thức / hướng dẫn tự khắc phục
│   └── scrAdmin.pa.yaml           # Quản trị & theo dõi vận hành
├── Component Library: ithd_library_5732b ("IT Help Desk Component Library")
│   └── Components/cmpSideBar.pa.yaml  # Thanh điều hướng dùng chung
├── Power Automate Cloud Flows (src/Workflows/)
│   └── GetDetailITSupportTicket       # Trigger khi có Ticket mới trên SharePoint
└── Dữ liệu & Cấu hình động
    ├── SharePoint List: "IT Support Ticket"
    ├── Environment Variables: ithd_env_site, ithd_env_it_support_ticket
    └── Connection Reference: ithd_env_sharepoint_connector
```

---

## 3. Luồng dữ liệu & Tích hợp
1. **Canvas App ↔ SharePoint Online**:
   - Đọc/ghi trực tiếp danh sách `IT Support Ticket` qua connector `shared_sharepointonline`.
   - Mọi truy vấn `Filter`, `LookUp`, `SortByColumns` bắt buộc đảm bảo **Delegatable** để hỗ trợ >2.000 bản ghi.
2. **Canvas App ↔ Component Library**:
   - Màn hình sử dụng component điều hướng `cmpSideBar` từ `ithd_library_5732b` và áp dụng Design System theo [DESIGN.md](../DESIGN.md).
3. **SharePoint Online ↔ Power Automate**:
   - Flow `GetDetailITSupportTicket` lắng nghe sự kiện `When_an_item_is_created` trên `IT Support Ticket` (chu kỳ 3 phút) thông qua Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`) và Connection Reference (`ithd_env_sharepoint_connector`).

---

## 4. Quy trình phát triển (Superpowers + Spec-Driven)
Mọi tính năng mới hoặc sửa lỗi lớn đi theo quy trình `obra/superpowers`:
1. **`brainstorming`**: Làm rõ yêu cầu và chốt thiết kế → lưu tại `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`.
2. **`writing-plans`**: Lập kế hoạch triển khai từng bước → lưu tại `docs/superpowers/plans/YYYY-MM-DD-<feature>.md`.
3. **`executing-plans`** / **`systematic-debugging`**: Triển khai hoặc sửa lỗi, luôn đối chiếu [CONTRACTS.md](./CONTRACTS.md) và [DESIGN.md](../DESIGN.md).
4. **`verification-before-completion`**: Kiểm chứng Delegation, không hardcode URL/GUID, kiểm tra diff trên `canvas-source/*/Other/Src/*.pa.yaml` trước khi đóng gói/import lên Cloud.
