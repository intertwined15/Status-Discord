# Status-Discord
Hiện Status Lên Discord

📌 HƯỚNG DẪN SỬ DỤNG TOOL TREO RPC DISCORD

1️⃣ Cài đặt thư viện
Mở Terminal / CMD tại thư mục chứa tool và chạy:
pip install discord.py-self

2️⃣ Cấu hình tài khoản (file index.py)
Mở file index.py và điền thông tin vào mục ACCOUNTS:
• token: Token tài khoản Discord cá nhân
• application_id: ID của Application (lấy tại Discord Developer Portal)
• large_image: Link ảnh (URL trực tiếp) hoặc tên Asset ảnh
• name: Tên trạng thái hoạt động (Playing ...)

(Tùy chọn) Sửa nội dung hiển thị trong hàm _set_rpc():
• details / state: Dòng mô tả chi tiết bên dưới tên trạng thái
• buttons: Tên 2 nút bấm hiển thị trên RPC
• button_urls: Link tương ứng khi bấm vào 2 nút
💡 Muốn treo nhiều acc cùng lúc, chỉ cần copy thêm khối { ... }, trong danh sách ACCOUNTS.

3️⃣ Khởi chạy Tool
• Chạy trực tiếp (Windows / Linux):
  python3 index.py

• Chạy tự động restart khi sập (Linux / VPS):
  chmod +x restart.sh
  ./restart.sh

⚠️ Lưu ý: Không chia sẻ file index.py đã điền Token cho người khác để tránh mất tài khoản. Nếu báo lỗi "sai token", hãy kiểm tra và thay Token mới.
```[cite: 1, 2]
