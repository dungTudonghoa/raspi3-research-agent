# Phần cứng cho Raspberry Pi 3 Model B V1.2

## Bạn có HDMI nhưng chưa có microSD?

**HDMI là đầu ra hình ảnh**, không truyền hệ điều hành hay cấp điện cho Pi. Cổng HDMI trên laptop thường cũng là *output*, không phải màn hình thu tín hiệu. Không thể cài OS lần đầu cho Pi 3B chỉ bằng dây HDMI.

## Cần chuẩn bị

1. **Thẻ microSD** (khuyên dùng 16–32 GB) có Raspberry Pi OS Lite, và **đầu đọc microSD** dùng trên máy tính.
2. **Nguồn micro-USB 5 V / 2.5 A** đủ chất lượng cho Pi 3B. Dây HDMI không cấp nguồn.
3. **Mạng**: cáp Ethernet tới router hoặc cấu hình Wi-Fi 2.4 GHz bằng Raspberry Pi Imager.
4. **Màn hình HDMI có cổng HDMI input + bàn phím USB** là tùy chọn nếu Human thiết lập SSH/headless trước khi ghi thẻ.
5. **Máy tính** cài Raspberry Pi Imager để ghi thẻ và SSH vào Pi.

## Trình tự

1. Dùng Raspberry Pi Imager chọn Raspberry Pi OS Lite và thẻ microSD.
2. Trước khi ghi, cấu hình hostname, user, Wi-Fi (nếu cần), bật SSH và mật khẩu/khóa SSH.
3. Gắn thẻ đã ghi vào Pi; cắm Ethernet nếu có; kết nối nguồn micro-USB cuối cùng.
4. Xác minh Pi lên mạng rồi đăng nhập qua SSH; không đoán IP hoặc user.
5. Cài mã nguồn và thử API theo `docs/deployment.md`; Human ghi nhận log, RAM và thời gian trả lời.

## Có thể boot không cần microSD?

Pi **3B** có thể hỗ trợ USB mass storage boot, nhưng thường cần **bật USB boot OTP qua một lần khởi động bằng microSD**. Không giả định OTP đã kích hoạt. Do đó, lần đầu hãy mua/mượn microSD; USB boot chỉ cân nhắc sau.

Nguồn chính thức:
- https://www.raspberrypi.com/products/raspberry-pi-3-model-b/
- https://www.raspberrypi.com/documentation/computers/getting-started.html
- https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
