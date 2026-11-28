---
name: ithd-sync-solution
description: >-
  Safely synchronizes ITHelpDeskSolution between Power Platform Cloud and the local
  product/ITHelpDeskSolution directory (both src/ and canvas-source/) without triggering
  Windows file-lock errors. Activate whenever the user asks to pull, sync, download,
  refresh, or unpack the latest solution or Canvas App changes from the cloud.
---

# Quy Trình Đồng Bộ An Toàn Cloud ↔ Local (`ithd-sync-solution`)

Sử dụng quy trình này thay cho `pac solution sync` trực tiếp trên Windows để tránh lỗi khóa thư mục `The process cannot access the file '...\src' because it is being used by another process` khi IDE đang mở file trong dự án.

## Bước 1: Kiểm tra thay đổi trên Power Apps Studio trước khi kéo về
1. Nếu vừa sửa Canvas App qua phiên Coauthoring (`.pa.yaml`) hoặc trực tiếp trên trình duyệt, nhắc người dùng đảm bảo đã bấm **Save** và **Publish** trên Power Apps Studio trước khi xuất Solution (vì `pac solution export` chỉ lấy phiên bản đã lưu trong Dataverse).
2. Kiểm tra môi trường kết nối hiện tại:
   ```powershell
   pac auth list
   pac org who
   ```
   Đảm bảo đang trỏ đúng môi trường chứa `ITHelpDeskSolution` (Dev: `Tu, Tran Duy Anh` — `https://org06d97c83.crm5.dynamics.com/`). Nếu chưa đúng, chọn lại bằng `pac auth select --index <so_thu_tu>`.

## Bước 2: Xuất và giải nén đè an toàn vào `src/`
Chạy tuần tự các lệnh sau tại `product/ITHelpDeskSolution`:

```powershell
Set-Location "d:\Antigravity\IT Help Desk Project\product\ITHelpDeskSolution"
$tmpZip = Join-Path $env:TEMP "ITHelpDeskSolution.zip"
$tmpManagedZip = Join-Path $env:TEMP "ITHelpDeskSolution_managed.zip"
Remove-Item $tmpZip, $tmpManagedZip -ErrorAction SilentlyContinue

pac solution export --name ITHelpDeskSolution --path $tmpZip --managed false --async
pac solution export --name ITHelpDeskSolution --path $tmpManagedZip --managed true --async
pac solution unpack --zipfile $tmpZip --folder "src" --packagetype Both --allowDelete --allowWrite --clobber
Remove-Item $tmpZip, $tmpManagedZip -ErrorAction SilentlyContinue
```

## Bước 3: Đồng bộ mã nguồn giải nén sang `canvas-source/`
Giải nén toàn bộ các file `.msapp` trong `src/CanvasApps/` sang `canvas-source/` để giữ lịch sử Git diff chính xác 100%:

```powershell
pac canvas unpack --msapp "src\CanvasApps\ithd_ithelpdeskcanvasapp_49c5a_DocumentUri.msapp" --sources "canvas-source\ithd_ithelpdeskcanvasapp_49c5a" --overwrite
pac canvas unpack --msapp "src\CanvasApps\ithd_library_5732b_DocumentUri.msapp" --sources "canvas-source\ithd_library_5732b" --overwrite
```

## Bước 4: Hậu kiểm & Cập nhật Hợp đồng
1. Kiểm tra `src/Other/Solution.xml` còn nguyên vẹn và đối chiếu `<RootComponents>`.
2. Nếu trên Cloud vừa có thêm Cột SharePoint mới, Biến môi trường mới, Connection Reference mới hoặc Flow mới, cập nhật ngay vào các file tương ứng trong `ai-architecture/contracts/` và `component-registry.yaml`.
