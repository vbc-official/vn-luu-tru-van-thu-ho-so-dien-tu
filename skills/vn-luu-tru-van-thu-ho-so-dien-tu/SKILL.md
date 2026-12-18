---
name: vn-luu-tru-van-thu-ho-so-dien-tu
description: >-
  Kích hoạt khi: Doanh nghiệp muốn chuẩn hóa hệ thống lưu trữ công văn, hợp đồng, quyết định để phục vụ thanh tra, kiểm toán. Thiết lập quy trình tiếp nhận văn bản đến, cấp số văn bản đi, đặt tên tệp lưu trữ điện tử, lập Danh mục hồ sơ và bảo quản hồ sơ công việc theo Nghị định 30/2020/NĐ-CP và Luật Lưu trữ. Đầu ra: Bảng quy tắc cấp số ký hiệu và đặt tên file điện tử.
---

# Quản lý Công tác Văn thư, Sổ Đăng ký Văn bản Đi Đến và Lập Hồ sơ Lưu trữ Điện tử

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Repository:** `vbc-official/vn-luu-tru-van-thu-ho-so-dien-tu`

## 1. Khi nào kích hoạt
- Doanh nghiệp muốn chuẩn hóa hệ thống lưu trữ công văn, hợp đồng, quyết định để phục vụ thanh tra, kiểm toán.
- Cần quy tắc đánh số ký hiệu văn bản đi thống nhất toàn công ty.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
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


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cơ cấu phòng ban** | Mã viết tắt tên công ty và các phòng ban ban hành văn bản. |
| **Hệ thống loại văn bản** | Quyết định (QĐ), Công văn (CV), Thông báo (TB), Hợp đồng (HĐ), Biên bản (BB). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Chuẩn hóa quy tắc cấp số và ký hiệu văn bản đi
  - Quy định cấu trúc Số/Ký hiệu: [Số thứ tự]/[Chữ viết tắt tên loại văn bản]-[Chữ viết tắt tên cơ quan] (ví dụ: 05/QĐ-VBC).
  - Thiết lập Sổ đăng ký văn bản đi và Sổ đăng ký văn bản đến theo năm.

### Bước 2: Chuẩn hóa lập hồ sơ và đặt tên file lưu trữ
  - Quy ước đặt tên file không dấu: YYYYMMDD_SoKyHieu_TrichYeuNgan.pdf.
  - Lập Mục lục hồ sơ từng vụ việc (hồ sơ thuế, hồ sơ BCT, hồ sơ nhân sự, hồ sơ hợp đồng).

## 5. Công thức & Quy tắc kiểm soát
- Số văn bản đánh liên tục từ 01 bắt đầu từ ngày 01/01 đến hết ngày 31/12 hằng năm.
- Riêng Công văn không ghi chữ 'CV' trong ký hiệu theo chuẩn cơ quan nhà nước (chỉ ghi Số/CơQuan-ĐơnVị), doanh nghiệp có thể quy ước rõ trong Quy chế văn thư.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Cấp trùng số văn bản hoặc lưu file không gắn ngày/trích yếu khiến không thể tra cứu khi thanh tra.
- [!] Không lưu bản gốc có đủ dấu đỏ/chữ ký số cùng phụ lục.

### Checklist đầu ra bắt buộc
- [ ] Bảng quy tắc cấp số ký hiệu và đặt tên file điện tử
- [ ] Mẫu Sổ văn bản đi/đến và Danh mục hồ sơ lưu trữ năm
