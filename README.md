# 🔐 HashVerify

![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![GitHub stars](https://img.shields.io/github/stars/trietpko2002/hashverify?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Free%20%26%20Open%20Source-orange?style=for-the-badge)

**HashVerify** là một công cụ mã nguồn mở hoàn toàn miễn phí (phi thương mại), được phát triển bằng Python nhằm giúp người dùng kiểm tra và xác minh tính toàn vẹn của dữ liệu.

Với giao diện mang phong cách công nghệ (Tech UI), phần mềm cung cấp trải nghiệm trực quan, mượt mà và an toàn cho cộng đồng.

---

## ✨ Tính năng chính

- ⚡ **Quét đa nguồn**
  - Văn bản (**Text**)
  - Tệp tin (**Local File**)
  - Đường dẫn (**URL**)

- 🔐 **Thuật toán hỗ trợ**
  - MD5
  - SHA-1
  - SHA-256
  - SHA-512

- 🚀 **Hiệu năng cao (Multi-threading)**
  - Xử lý nền, tránh treo ứng dụng khi scan file lớn

- 📊 **Theo dõi trực quan**
  - Thanh tiến trình (Progress Bar) realtime

- ✅ **Tự động đối chiếu**
  - So sánh hash ngay lập tức
  - Phát hiện file bị sửa đổi hoặc lỗi

---

## 🛠️ Yêu cầu hệ thống

- **Hệ điều hành:** Windows / Linux / macOS  
- **Python:** 3.10 trở lên  
- **Thư viện cần thiết:**
  ```bash
  customtkinter
  requests
  pillow
📥 Cài đặt
1. Clone dự án
```bash
git clone https://github.com/trietpko2002/hashverify.git
cd hashverify
```
2. Cài thư viện
```
pip install customtkinter requests pillow
```
3. (Tuỳ chọn) Tuỳ biến giao diện
Tải ảnh nền công nghệ bạn thích
Đổi tên thành:
tech_bg.jpg
Đặt cùng thư mục với main.py
🚀 Hướng dẫn sử dụng
Chạy ứng dụng
python main.py
🧩 Các chế độ hoạt động
🔤 Check Text
Dán văn bản / code / mật khẩu
Nhấn Scan để tạo hash
📁 Check File
Chọn file từ máy
Hệ thống tự động xử lý
🌐 Check Link
Dán Direct Link
Quét trực tiếp qua mạng (không lưu file)
🔍 Xác minh dữ liệu (Verify)
Chọn thuật toán (VD: SHA-256)

Dán hash gốc vào ô:

Nhập mã Hash có sẵn...
Nhấn KHỞI ĐỘNG SCAN
📊 Kết quả
🟢 MÃ KHỚP NHAU → Dữ liệu an toàn
🔴 KHÔNG KHỚP → Dữ liệu đã bị thay đổi
🤝 Đóng góp

Dự án phi thương mại – hoan nghênh mọi đóng góp!

Quy trình:
# Fork repo

# Tạo branch mới
```bash
git checkout -b feature/TenTinhNang
```
# Commit
```bash
git commit -m "Thêm tính năng mới"
```
# Push
```bash
git push origin feature/TenTinhNang
```
Sau đó tạo Pull Request

## License

 - Dự án sử dụng MIT License

 - Tự do sử dụng
 - Tự do chỉnh sửa
 - Tự do phân phối

Xem file LICENSE để biết thêm chi tiết.

## Tác giả
```bash
trietpko2002
```
Dự án phục vụ mục đích học tập và chia sẻ mã nguồn ❤️
