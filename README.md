# 📅 Momento — Lịch 12 Tháng & Quản Lý Sự Kiện Tối Giản

**Momento** là ứng dụng lịch 12 tháng trên Windows mang phong cách tối giản (Console / Minimalist UI), hỗ trợ theo dõi ngày lễ Việt Nam, quản lý ghi chú cá nhân theo từng ngày, tùy biến giao diện và ảnh nền toàn cửa sổ.

## ✨ Tính năng nổi bật

- **Hiển thị trọn vẹn 12 tháng trong 1 màn hình:** Nhảy nhanh đến bất kỳ năm nào (`<`, `>`, hoặc nhập trực tiếp số năm) và quay về hôm nay chỉ với 1 cú nhấp.
- **Tự động nhận diện ngày lễ & sự kiện:**
  - 🔴 **Lễ lớn:** Tết Dương lịch, Tết Âm lịch (29/30 Tết, Mùng 1–3), Giỗ Tổ Hùng Vương (10/3 ÂL), 30/4, 1/5, 2/9, Giáng Sinh.
  - 🟡 **Ngày kỷ niệm:** 14/2, 8/3, 20/10, 20/11, Halloween...
  - 🔵 **Ghi chú cá nhân:** Thêm, chỉnh sửa, xóa ghi chú trực tiếp cho từng ngày (tự động lưu vào `notes.json`).
- **Danh sách tổng hợp sự kiện theo tháng (`≡ Danh sách`):** Xem nhanh toàn bộ ngày lễ và ghi chú trong năm, nhấp vào thẻ để nhảy thẳng tới ngày tương ứng.
- **Tùy biến giao diện & chủ đề (`⚙`):**
  - 7 bộ giao diện tích hợp sẵn (*Dark, Light, Dracula, Nord, Tokyo Night, Gruvbox, Matrix Console*) + chế độ tự phối mã màu **Custom Hex**.
  - Hiệu ứng Console theo mùa lễ hội (*Noel, Tết, Halloween* — tự động bật theo ngày hoặc xem thử).
  - Hỗ trợ đặt **ảnh nền toàn ứng dụng** kèm thanh điều chỉnh độ sáng/tối để luôn rõ chữ.
- **Bố cục thông minh & thanh Zoom kiểu Word:** Tự động co giãn tỉ lệ lịch khi bật/tắt panel bên phải, hỗ trợ kéo resize ngang/dọc và phóng to/thu nhỏ lưới lịch theo `%`.

---

## 🚀 Cách tải & chạy thử (Dành cho người dùng cuối)

1. Truy cập mục **[Releases](../../releases)** ở cột bên phải.
2. Tải tệp **`Momento_v1.0.0_win64.zip`** (hoặc `Momento.exe`) trong bản phát hành mới nhất.
3. Giải nén và chạy trực tiếp **`Momento.exe`** (không cần cài đặt Python; dữ liệu `notes.json` và `config.json` sẽ tự động lưu ngay cạnh file chạy).

---

## 🛠️ Chạy từ mã nguồn (Dành cho lập trình viên)

### Yêu cầu môi trường
- Python 3.9 trở lên (Windows 10/11)
- Thư viện `Pillow` (để hỗ trợ ảnh nền PNG/JPG/WEBP chất lượng cao)

### Cài đặt & chạy
```bash
git clone [https://github.com/](https://github.com/)<ten-github-cua-ban>/momento.git
cd momento
pip install pillow
python momento.py