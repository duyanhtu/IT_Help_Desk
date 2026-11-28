---
name: ithd-prepack-audit
description: >-
  Audits product/ITHelpDeskSolution before running pac solution pack or pac solution import.
  Activate whenever the user wants to validate, audit, pack, or deploy ITHelpDeskSolution
  to Dev, UAT, or Production.
---

# Quy Trình Rà Lỗi Trước Khi Đóng Gói (`ithd-prepack-audit`)

Luôn chạy quy trình kiểm định này trước khi thực thi `pac solution pack` và `pac solution import` để ngăn lỗi hỏng Solution hoặc dính cấu hình cứng trên Cloud.

## Bước 1: Kiểm tra tính toàn vẹn cấu trúc `product/ITHelpDeskSolution/src/`
1. Xác nhận `src/Other/Solution.xml` và `src/Other/Customizations.xml` tồn tại, đúng định dạng XML và `<UniqueName>` là `ITHelpDeskSolution`.
2. Kiểm tra không có file lạ (`.md`, `.bak`, thư mục tạm) lọt vào trong `src/`.
3. Kiểm tra toàn bộ file `.json` trong `src/Workflows/` parse JSON hợp lệ:
   ```powershell
   Get-ChildItem "d:\Antigravity\IT Help Desk Project\product\ITHelpDeskSolution\src\Workflows\*.json" | ForEach-Object {
     Get-Content -Raw $_.FullName | ConvertFrom-Json | Out-Null
     Write-Output "OK: $($_.Name)"
   }
   ```

## Bước 2: Quét phát hiện Hardcode & Vi phạm Prefix
1. Kiểm tra các Cloud Flow trong `src/Workflows/*.json`:
   - `dataset` và `table` trong `inputs.parameters` phải tham chiếu `@parameters('...')` gắn với Environment Variables (`ithd_env_site`, `ithd_env_it_support_ticket`), **không** điền URL hoặc GUID trực tiếp trong `inputs.parameters`.
   - `connectionReferences` phải trỏ về `ithd_env_sharepoint_connector` (hoặc các connector chuẩn mang tiền tố `ithd_`).
2. Kiểm tra `Connections.json` trong `canvas-source/*`: đảm bảo `datasetOverride` và `tableNameOverride` gắn với `environmentVariableName`.

## Bước 3: Kiểm tra đồng bộ giữa `canvas-source/` và `src/CanvasApps/*.msapp`
- Nếu lập trình viên vừa sửa trực tiếp file `.fx.yaml` trong `canvas-source/` (thay vì kéo từ Studio về), bắt buộc chạy `pac canvas pack` để cập nhật lại file `*_DocumentUri.msapp` trong `src/CanvasApps/` trước khi chạy `pac solution pack`.

## Bước 4: Rà soát Checklist Cổng Chặn
Đối chiếu lần cuối với:
- `ai-architecture/checklists/pre-pack-gate.md`
- `ai-architecture/checklists/delegation-security-gate.md`

Chỉ khi toàn bộ các mục đạt yêu cầu mới tiến hành chạy `pac solution pack` và `pac solution import`.
