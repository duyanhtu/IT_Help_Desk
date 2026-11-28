---
name: ithd-feature-workflow
description: >-
  End-to-end Spec-Driven workflow for designing and implementing a new feature or screen
  in the IT Help Desk Power Platform project. Activate whenever the user requests adding
  a new feature, screen, component, SharePoint column integration, or Cloud Flow in ITHelpDeskSolution.
---

# Quy Trình Phát Triển Tính Năng Chuẩn (`ithd-feature-workflow`)

Thực hiện tuần tự 5 giai đoạn dưới đây để đảm bảo mọi tính năng mới không phá vỡ cấu trúc Solution, không vi phạm Delegation và luôn đồng bộ với bộ Hợp đồng trung tâm.

## Giai đoạn 1: Đọc Hợp đồng (Read Contracts)
Chỉ đọc các file liên quan trực tiếp tới yêu cầu:
1. `ai-architecture/constitution.md` và `contracts/naming-convention.md`.
2. Nếu liên quan dữ liệu: `contracts/sharepoint/_index.yaml` → file schema bảng cụ thể (ví dụ `sp-tickets.yaml`), `contracts/state-machines.yaml`, `contracts/security-matrix.yaml`.
3. Nếu liên quan giao diện: `contracts/ui/design-tokens.yaml` và `contracts/ui/component-library.yaml`.
4. Nếu liên quan tự động hóa: `contracts/flows/_index.yaml` và `contracts/env-variables.yaml` / `connection-refs.yaml`.

## Giai đoạn 2: Cập nhật Spec & Viết Test trước (Spec & BDD Test First)
1. Tạo hoặc cập nhật file đặc tả tính năng tại phân hệ tương ứng trong `ai-architecture/specs/<phan-he>/Fxxx-<ten>.md` và đăng ký vào `specs/_index.md`.
2. Viết kịch bản kiểm thử chấp nhận (Given-When-Then) tương ứng tại `ai-architecture/tests/acceptance/<phan-he>/Fxxx-<ten>.test.md`.
3. Nếu tính năng cần thêm Data Source / Cột SharePoint mới chưa tồn tại: dừng lại hướng dẫn người dùng tạo hoặc kết nối trong Power Apps Studio (theo chuẩn Environment Variable), sau đó xác minh schema trước khi viết code.

## Giai đoạn 3: Thực thi (Implementation)
- **Với Canvas App / Component Library:**
  - Ưu tiên chỉnh sửa qua phiên **Canvas Authoring MCP** (`connect` → `sync_canvas` vào thư mục `.pa.yaml` chuyên biệt → chỉnh sửa → `compile_canvas` cho tới khi `Validation PASSED`).
  - Mọi công thức đọc bảng lớn phải kiểm tra Delegation theo `checklists/delegation-security-gate.md`.
  - Mọi lệnh ghi dữ liệu (`Patch`, `Remove`) phải bọc trong `IfError(..., Notify(..., NotificationType.Error))`.
- **Với Power Automate Cloud Flow:**
  - Dùng `OpenApiConnection` tham chiếu `ithd_env_sharepoint_connector` và truyền Site/List qua `ithd_env_site` / `ithd_env_it_support_ticket`.
  - Kiểm tra cú pháp JSON hợp lệ trước khi đóng gói hoặc cập nhật.

## Giai đoạn 4: Đồng bộ & Kiểm định (Sync & Audit)
1. Sau khi kiểm tra trên Studio và bấm **Save & Publish**, thực hiện đồng bộ về `product/ITHelpDeskSolution/` theo skill `ithd-sync-solution`.
2. Dọn sạch thư mục tạm `.pa.yaml` nếu không còn dùng.
3. Chạy rà soát chất lượng theo skill `ithd-prepack-audit`.

## Giai đoạn 5: Cập nhật Sổ bộ (Update Registry)
1. Cập nhật trạng thái tính năng trong `ai-architecture/specs/_index.md`.
2. Cập nhật `ai-architecture/contracts/component-registry.yaml` và `CHANGELOG.md` nếu có thay đổi thành phần cấp Solution.
