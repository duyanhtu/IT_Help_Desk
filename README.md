# IT Help Desk Project (Power Platform + SharePoint Online)

Hệ thống tiếp nhận, phân loại, xử lý và theo dõi SLA cho yêu cầu hỗ trợ CNTT nội bộ (**IT Help Desk**), được xây dựng trên nền tảng **Microsoft Power Platform** (Canvas Apps, Component Library, Power Automate Cloud Flows) kết hợp lưu trữ trên **SharePoint Online** và quản lý vòng đời ứng dụng (ALM) theo quy trình **Superpowers + Contract-First**.

---

## 1. Thông tin định danh Solution

| Thuộc tính | Giá trị |
| :--- | :--- |
| **Solution Unique Name** | `ITHelpDeskSolution` |
| **Solution Display Name** | `IT Help Desk Solution` |
| **Phiên bản hiện tại** | `1.0` |
| **Publisher / Prefix** | `ITHelpDesk` / `ithd_` (Option Value Prefix: `36518`) |
| **Môi trường Dev (Cloud)** | `Tu, Tran Duy Anh` (`https://org06d97c83.crm5.dynamics.com/` — Env ID: `7d248233-3275-e1e7-b360-eb7b2991719b`) |
| **SharePoint Site (Dev)** | Cấu hình động qua biến môi trường `ithd_env_site` |

---

## 2. Cấu trúc thư mục tổng thể

```text
IT_Help_Desk/
├── AGENTS.md                   # Luật tối thượng & bảng điều hướng cho AI Agent
├── DESIGN.md                   # Ngôn ngữ thiết kế UI & Design Tokens
├── README.md                   # Tổng quan dự án & sổ tay lệnh PAC CLI nhanh
├── CHANGELOG.md                # Lịch sử phiên bản Solution (khớp với Solution.xml)
├── .agents/                    # Workspace Rules, Skills (Superpowers, Power Platform...) & MCP
├── docs/                       # Kiến trúc, hợp đồng dữ liệu & hồ sơ Superpowers
│   ├── ARCHITECTURE.md         # Kiến trúc hệ thống & thành phần Solution
│   ├── CONTRACTS.md            # Schema SharePoint List, Env Vars, Connection Refs, Flow I/O
│   └── superpowers/            # Đặc tả (specs/) và kế hoạch (plans/) do Superpowers quản lý
└── product/
    └── ITHelpDeskSolution/     # Vùng mã nguồn Power Platform chuẩn Microsoft PAC CLI
        ├── ITHelpDeskSolution.cdsproj
        ├── canvas-source/      # Mã nguồn giải nén của Canvas App & Component Library (xem .pa.yaml ở Other/Src/)
        └── src/                # Thư mục nguồn duy nhất được đọc khi đóng gói Solution (.zip)
```

---

## 3. Hướng dẫn nhanh các lệnh PAC CLI

### 3.1. Kiểm tra & chọn đúng môi trường làm việc

```powershell
# Xem danh sách profile xác thực hiện có
pac auth list

# Chuyển sang profile môi trường Dev (Tu, Tran Duy Anh - org06d97c83)
pac auth select --index 1

# Xác nhận tổ chức đang kết nối
pac org who
```

### 3.2. Kéo Solution mới lần đầu về máy (`clone`)

*(Chỉ dùng khi khởi tạo máy mới chưa có thư mục `ITHelpDeskSolution.cdsproj`)*

```powershell
pac solution clone --name ITHelpDeskSolution --outputDirectory "D:\Antigravity\IT_Help_Desk\product\ITHelpDeskSolution" --packagetype Both --async
```

### 3.3. Đồng bộ cập nhật từ Cloud về máy an toàn (`export` + `unpack`)

> **Lưu ý trên Windows:** Không nên dùng `pac solution sync` khi đang mở dự án trong IDE vì lệnh `sync` xóa trắng cả thư mục `src/` và dễ bị chặn bởi khóa file (`being used by another process`). Hãy dùng cụm lệnh dưới đây để ghi đè an toàn từng file:

```powershell
cd "D:\Antigravity\IT_Help_Desk\product\ITHelpDeskSolution"

# 1. Xuất gói Unmanaged & Managed ra thư mục tạm
pac solution export --name ITHelpDeskSolution --path "$env:TEMP\ITHelpDeskSolution.zip" --managed false --async
pac solution export --name ITHelpDeskSolution --path "$env:TEMP\ITHelpDeskSolution_managed.zip" --managed true --async

# 2. Giải nén đè an toàn vào src/
pac solution unpack --zipfile "$env:TEMP\ITHelpDeskSolution.zip" --folder "src" --packagetype Both --allowDelete --allowWrite --clobber

# 3. Giải nén mã nguồn Canvas App & Component Library ra canvas-source/ để theo dõi Git diff & .pa.yaml (trong Other/Src/)
pac canvas unpack --msapp "src\CanvasApps\ithd_ithelpdeskcanvasapp_49c5a_DocumentUri.msapp" --sources "canvas-source\ithd_ithelpdeskcanvasapp_49c5a" --overwrite
pac canvas unpack --msapp "src\CanvasApps\ithd_library_5732b_DocumentUri.msapp" --sources "canvas-source\ithd_library_5732b" --overwrite

# 4. Dọn file tạm
Remove-Item "$env:TEMP\ITHelpDeskSolution.zip", "$env:TEMP\ITHelpDeskSolution_managed.zip" -ErrorAction SilentlyContinue
```

### 3.4. Đóng gói & đẩy từ máy lên lại Cloud (`pack` + `import`)

*(Nếu bạn có sửa code trực tiếp trong `canvas-source/`, hãy chạy `pac canvas pack` cập nhật lại file `.msapp` trước khi chạy bước 1 dưới đây.)*

```powershell
cd "D:\Antigravity\IT_Help_Desk\product\ITHelpDeskSolution"

# 1. Đóng gói thư mục src/ thành gói Solution Unmanaged (.zip)
pac solution pack --zipfile "bin\ITHelpDeskSolution.zip" --folder "src" --packagetype Unmanaged

# 2. Import lên Cloud, ghi đè thay đổi, kích hoạt lại Flows và Publish
pac solution import --path "bin\ITHelpDeskSolution.zip" --force-overwrite --activate-plugins --publish-changes --async
```

---

## 4. Quy trình làm việc cùng AI Agent (`obra/superpowers`)

1. **Brainstorm & Thiết kế**: Bắt đầu tính năng mới với skill `brainstorming` → chốt đặc tả tại `docs/superpowers/specs/`.
2. **Lập kế hoạch**: Dùng skill `writing-plans` → chia nhỏ công việc tại `docs/superpowers/plans/`, luôn đối chiếu `docs/CONTRACTS.md` và `DESIGN.md`.
3. **Triển khai & Debug**: Thực hiện theo kế hoạch (`executing-plans`) hoặc gỡ lỗi bài bản (`systematic-debugging`), theo dõi Power Fx diff tại `product/ITHelpDeskSolution/canvas-source/*/Other/Src/*.pa.yaml`.
4. **Kiểm chứng trước khi hoàn tất**: Dùng `verification-before-completion` để kiểm tra Delegation, prefix `ithd_`, không hardcode URL/GUID trước khi `pac solution pack` và import lên Cloud.
