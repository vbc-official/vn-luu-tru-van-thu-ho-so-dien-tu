# Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Kho độc lập:** `vbc-official/vn-luu-tru-van-thu-ho-so-dien-tu` | **Giấy phép:** MIT

Thiết lập quy trình tiếp nhận văn bản đến, cấp số văn bản đi, đặt tên tệp lưu trữ điện tử, lập Danh mục hồ sơ và bảo quản hồ sơ công việc theo Nghị định 30/2020/NĐ-CP và Luật Lưu trữ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 2 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 2 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 2 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn chuẩn hóa hệ thống lưu trữ công văn, hợp đồng, quyết định để phục vụ thanh tra, kiểm toán.
- Cần quy tắc đánh số ký hiệu văn bản đi thống nhất toàn công ty.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `vn-luu-tru-van-thu-ho-so-dien-tu` để thực hiện: Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 30/2020/NĐ-CP (Chương III: Quản lý văn bản và Chương IV: Lập hồ sơ và nộp lưu hồ sơ).
- Luật Lưu trữ hiện hành.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ cấu phòng ban** | Mã viết tắt tên công ty và các phòng ban ban hành văn bản. |
| **Hệ thống loại văn bản** | Quyết định (QĐ), Công văn (CV), Thông báo (TB), Hợp đồng (HĐ), Biên bản (BB). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Cơ cấu phòng ban": "<Mã viết tắt tên công ty và các phòng ban ban hàn>",
  "Hệ thống loại văn bản": "<Quyết định (QĐ), Công văn (CV), Thông báo (TB), >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn hóa quy tắc cấp số và ký hiệu văn bản đi
  - Quy định cấu trúc Số/Ký hiệu: [Số thứ tự]/[Chữ viết tắt tên loại văn bản]-[Chữ viết tắt tên cơ quan] (ví dụ: 05/QĐ-VBC).
  - Thiết lập Sổ đăng ký văn bản đi và Sổ đăng ký văn bản đến theo năm.

### Bước 2: Chuẩn hóa lập hồ sơ và đặt tên file lưu trữ
  - Quy ước đặt tên file không dấu: YYYYMMDD_SoKyHieu_TrichYeuNgan.pdf.
  - Lập Mục lục hồ sơ từng vụ việc (hồ sơ thuế, hồ sơ BCT, hồ sơ nhân sự, hồ sơ hợp đồng).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Số văn bản đánh liên tục từ 01 bắt đầu từ ngày 01/01 đến hết ngày 31/12 hằng năm.
- Riêng Công văn không ghi chữ 'CV' trong ký hiệu theo chuẩn cơ quan nhà nước (chỉ ghi Số/CơQuan-ĐơnVị), doanh nghiệp có thể quy ước rõ trong Quy chế văn thư.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cấp trùng số văn bản hoặc lưu file không gắn ngày/trích yếu khiến không thể tra cứu khi thanh tra.
- [!] Không lưu bản gốc có đủ dấu đỏ/chữ ký số cùng phụ lục.

### Checklist đầu ra bắt buộc
- [ ] Bảng quy tắc cấp số ký hiệu và đặt tên file điện tử
- [ ] Mẫu Sổ văn bản đi/đến và Danh mục hồ sơ lưu trữ năm

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/vn-luu-tru-van-thu-ho-so-dien-tu.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\vn-luu-tru-van-thu-ho-so-dien-tu` (Windows) hoặc `~/.gemini/config/plugins/vn-luu-tru-van-thu-ho-so-dien-tu` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/vn-luu-tru-van-thu-ho-so-dien-tu/` vào `.agents/skills/vn-luu-tru-van-thu-ho-so-dien-tu` hoặc `.claude/skills/vn-luu-tru-van-thu-ho-so-dien-tu`.

### Cấu trúc tệp trong Repository
```text
vn-luu-tru-van-thu-ho-so-dien-tu/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/vn-luu-tru-van-thu-ho-so-dien-tu/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
