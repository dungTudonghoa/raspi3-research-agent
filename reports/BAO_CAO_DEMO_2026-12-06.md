# Báo cáo nghiệm thu demo AI Q&A trên Raspberry Pi 3

**Bản báo cáo:** 05/12/2026 · **Họp báo cáo:** 06/12/2026 · **Trạng thái:** Hoàn thành MVP, cần thử khởi động lại Pi và đo thêm tải dài hạn.

## 1. Tóm tắt cho trưởng nhóm

Triển khai thành công hệ thống hỏi–đáp văn bản: Raspberry Pi 3 Model B (1 GB RAM) đóng vai trò API gateway; mô hình AI `openai/gpt-oss-20b` được suy luận trên Groq Cloud. Không chạy mô hình AI trên Raspberry Pi. Hệ thống dùng Python standard library, chạy nền qua systemd, API `/health` và `/v1/chat` (Bearer token), chỉ bind `127.0.0.1:8765`.

**Kết quả nổi bật:** 9/9 yêu cầu hỏi–đáp thực tế thành công; trung bình 0,804 giây/câu; P95 1,053 giây; tiến trình chiếm ~23,9 MiB RAM. **Không thể suy rộng số liệu này thành SLA** do mẫu nhỏ, câu hỏi ngắn và mạng tại một thời điểm.

## 2. Thiết bị, phần mềm và đo hiệu năng

| Chỉ tiêu | Số đo / trạng thái |
|---|---:|
| Thiết bị | Raspberry Pi 3 Model B, RAM khoảng 1 GB |
| OS / kiến trúc | Raspberry Pi OS Lite 64-bit / aarch64 |
| Python | 3.13.5 |
| AI provider / model | Groq Cloud / openai/gpt-oss-20b |
| Mã nguồn | https://github.com/dungTudonghoa/raspi3-research-agent |
| Nhánh main sau merge PR #1 | 38f08d89 |
| Bản chạy trên Pi | b4d1b346 |
| Test tự động | 11/11 PASS |
| Demo thật ngày 05/12 | 9/9 HTTP 200 + câu trả lời khác rỗng |
| Latency trung bình | **804,1 ms** |
| Median | **779,5 ms** |
| P95 nearest-rank (9 mẫu) | **1.053,3 ms** |
| Min / Max | **529,6 / 1.053,3 ms** |
| RSS tiến trình Python | **24.436 KiB ≈ 23,86 MiB** |
| RAM khả dụng toàn Pi | 730.992 KiB ≈ 713,9 MiB |
| Swap sử dụng | 0 KiB |
| systemd | active, enabled, Linger=yes |
| Security | API xác thực bearer; 401 nếu không có token; cấu hình bí mật mode 0600 |

**Phương pháp đo:** 9 yêu cầu tuần tự (3 phép tính, 3 giải thích MQTT, 3 so sánh HTTP/MQTT), Python `time.perf_counter()` từ trước POST tới khi nhận JSON trả lời đầy đủ trên `http://127.0.0.1:8765/v1/chat` của Pi. Pi tiếp tục gọi Groq qua HTTPS. Không đo TTFT, không bao gồm SSH, không stress test, chưa đo công suất bằng đồng hồ điện. Log không chứa câu hỏi hay thông tin xác thực. Dữ liệu gốc: `reports/benchmark-2026-12-05.json`.

### Số liệu từng lần (ms)

| Câu hỏi | Lần 1 | Lần 2 | Lần 3 |
|---|---:|---:|---:|
| Phép tính đơn giản | 709,2 | 764,8 | 600,6 |
| Giải thích MQTT | 529,6 | 779,5 | 907,2 |
| So sánh HTTP/MQTT | 963,8 | 1.053,3 | 928,7 |

## 3. Chi phí (giá kiểm tra 05/12/2026)

### 3.1. Chi phí vận hành

**Groq Free Plan:** phí token bằng **0 USD** trong giới hạn được cấp; theo tài liệu Groq, GPT OSS 20B có giới hạn tham chiếu 30 RPM, 1.000 RPD, 8.000 TPM, 200.000 TPD. Giới hạn tài khoản thực tế xem trên Groq Console; chạm một giới hạn trước sẽ dừng được yêu cầu. Không được hiểu là 1.000 câu mỗi ngày luôn được bảo đảm. Nguồn: https://console.groq.com/docs/rate-limits.

**Groq tính phí khi nâng cấp:** GPT OSS 20B có giá công bố **0,075 USD / 1 triệu input tokens**, **0,30 USD / 1 triệu output tokens**; https://console.groq.com/docs/models. Ví dụ ngân sách giả định 300 input + 200 output tokens/câu:

- Giá/câu: `(300×0.075 + 200×0.30)/1,000,000 = 0.0000825 USD`.
- 1.000 câu: **0,0825 USD**, khoảng **2.120 VND**.
- 10.000 câu: **0,825 USD**, khoảng **21.203 VND**.
- 100.000 câu: **8,25 USD**, khoảng **212.025 VND**.

Quy đổi trên bằng **25.700 VND/USD**, là tỷ giá trung tâm do NHNN công bố ngày 05/12/2026 trên trang VietinBank, không phải tỷ giá thanh toán thẻ; https://www.vietinbank.vn/en/ty-gia-khcn?t=rate. Token thực tế phụ thuộc độ dài câu hỏi, system prompt, reasoning và câu trả lời; không phải đo usage của benchmark.

**Điện Raspberry Pi:** chưa có đồng hồ công suất; chỉ dự toán với thiết bị hoạt động 24 giờ × 30 ngày ở mức giả định **5–12,5 W** (12,5 W là công suất đầu ra danh định của nguồn 5V/2.5A, **không phải mức điện tiêu thụ đo được**). Điện năng: **3,6–9,0 kWh/tháng**. Dùng giá điện bán lẻ bình quân tham chiếu **2.159,9037 VND/kWh chưa VAT** (EVN áp dụng từ 01/11/2026) thì **7.776–19.439 VND/tháng chưa VAT**; chi phí trên hóa đơn thực tế tùy bậc giá và tổn hao bộ nguồn. Nguồn: https://www.evn.com.vn/d/vi-VN/news/Dieu-chinh-gia-ban-le-dien-binh-quan-tu-ngay-01-thang-11-nam-2026-60-3569-510169.

**Máy chủ Cloud/VPS:** 0 VND cho thiết kế này; Pi chạy server tại chỗ và Groq thực hiện inference. **Tên miền/TLS/reverse proxy:** 0 VND trong demo dùng SSH tunnel và local API. **Internet:** dùng kết nối sẵn có; không tính cước tăng thêm, phụ thuộc hạ tầng.

### 3.2. Chi phí phần cứng

Phần lớn thiết bị đã sở hữu (Pi 3, microSD 16 GB, laptop Fedora); **không phát sinh mua mới trong lần triển khai này**, không có hóa đơn mua lịch sử nên *không xác định tổng CAPEX thực tế*. Nếu phải mua thay thế: tham khảo **Pi 3B cũ 990.000 VND** ở Chợ Tốt (giá một tin đăng, không bảo đảm còn hàng): https://www.chotot.com/tags/mua-ban-linh-kien/raspberry-pi-3 ; nguồn Raspberry Pi 3 chính hãng **từ 300.000 VND**: https://raspberrypi.vn/san-pham/official-raspberry-pi-3-power-supply-nguon-chinh-hang-cho-raspberry-pi-3 ; microSD tham khảo **79.000 VND** cho một tin sản phẩm (kiểm tra dung lượng và người bán trước mua): https://didongvietnam.com/tag/microsd-32gb-ti/ . Tổng tham chiếu tối thiểu từ những tin này **1.369.000 VND**, chưa vận chuyển, VAT và phụ kiện khác; **không phải báo giá chính thức**.

### 3.3. Kịch bản để báo cáo

| Kịch bản | Phí AI | Điện Pi/tháng ước tính | Tổng tiền tăng thêm |
|---|---:|---:|---:|
| Demo, có sẵn thiết bị, Groq Free hợp lệ | 0 VND | 7.776–19.439 VND nếu bật liên tục | chủ yếu là điện và Internet sẵn có |
| 1.000 câu/tháng, giả định gói trả phí | ~2.120 VND | 7.776–19.439 VND | ~9.896–21.559 VND/tháng (trước VAT) |
| 10.000 câu/tháng, giả định gói trả phí | ~21.203 VND | 7.776–19.439 VND | ~28.979–40.642 VND/tháng (trước VAT) |

**Không bao gồm:** công phát triển, laptop, thời gian quản trị, chi phí API ngoài model, phần mềm trả phí cá nhân, phí thẻ/tỷ giá, phụ kiện, hóa đơn Internet. Bảng chi phí là tính toán giả định, không phải hóa đơn.

## 4. Kiến trúc, điểm mạnh và giới hạn

`Fedora/SSH → Raspberry Pi 3 (HTTP API + bearer auth, localhost) → Groq HTTPS (GPT OSS 20B) → phản hồi JSON`.

- **Ưu điểm:** không cần GPU, không cần cài mô hình lớn, yêu cầu RAM thấp, phục vụ được bài toán demo hỏi–đáp text, có script triển khai/rollback, dữ liệu bí mật giữ trên Pi.
- **Giới hạn:** cần Internet và tài khoản Groq; API chỉ bind localhost, không có frontend web, không có model local/offline, không hỗ trợ nhiều người dùng đồng thời theo thiết kế, không benchmark chất lượng câu trả lời. Việc chat qua cloud có nghĩa nội dung câu hỏi được gửi tới nhà cung cấp.
- **Chưa nghiệm thu:** reboot Pi thực tế để kiểm tra auto-start sau reboot; benchmark đa người dùng và dài hạn; đồng hồ đo công suất; tài khoản Groq thực tế và phát sinh phí.

## 5. Quy trình trình diễn ngày 06/12

1. Cấp điện và kết nối Pi với mạng. Trên Fedora: `ssh dungna@192.168.1.132` (IP có thể thay đổi theo DHCP).
2. `systemctl --user is-active raspi-research-demo.service` → mong đợi `active`.
3. `bash ~/.local/share/raspi3-research-agent/current/scripts/ask.sh "MQTT là gì? Trả lời 2 câu."`.
4. Chạy `python3 ~/pi3-benchmark.py --repeats 3 --output /tmp/demo.json` để đo lại (lệnh này gọi Groq và tiêu thụ quota).
5. Trình bày giới hạn: cloud inference, không cam kết latency/SLA, kế hoạch nâng cấp.

## 6. Phát biểu 30 giây

“Nhóm đã chứng minh Raspberry Pi 3 với RAM 1 GB có thể làm bộ trung gian hỏi–đáp AI qua cloud mà không cần chạy mô hình lớn. Trên thiết bị thật, 9/9 yêu cầu thành công, thời gian phản hồi trung bình 0,804 giây và ứng dụng chiếm khoảng 23,9 MiB RAM. Chi phí token có thể bằng 0 trong quota demo miễn phí của Groq; nếu mở rộng, ví dụ 1.000 câu hỏi ngắn theo giả định tương đương khoảng 2.120 đồng tiền token ở mức giá công bố. Hướng tiếp theo là kiểm tra khởi động lại, đánh giá độ ổn định, giới hạn sử dụng và bảo mật khi nhiều người truy cập.”
