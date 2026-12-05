# Raspberry Pi 3 cloud AI Q&A — benchmark & cost report

**Đo trực tiếp:** 05/12/2026 15:22 ICT. **Dùng trong họp:** 06/12/2026.

## Kết luận

MVP Python Q&A API hoạt động trên Pi 3 (64-bit, Python 3.13.5, 1 GB RAM) và chuyển inference lên Groq model `openai/gpt-oss-20b`. **Không có mô hình AI chạy trên Pi.**

| Chỉ số | Kết quả |
|---|---:|
| Chat calls thành công | **9/9 (100% mẫu)** |
| Chat round-trip latency trung bình | **0.891 giây** |
| P50 | 0.952 giây |
| Min–max | 0.547–1.231 giây |
| P95 (nearest rank, n=9) | 1.231 giây (bằng max do mẫu nhỏ) |
| Health /health P50, n=10 | 3.5 ms |
| Python service RSS trước/sau | 24,360 / 24,420 KiB |
| MemAvailable sau phép đo | 735,136 KiB (~718 MiB) |
| Swap đang dùng | 0 B |
| Dịch vụ | active, enabled, Linger=yes |
| Unit test trên Pi | 11/11 pass |
| Cloud smoke test | Groq trả lời “4” cho “2+2?” |
| Rollback & restore | pass |

**Phương pháp:** chạy `time.perf_counter` trên Pi và gọi `127.0.0.1:8765/v1/chat`; 9 câu hỏi tuần tự, giãn 2 giây, chia 3 nhóm ngắn/vừa/dài. Tính toàn bộ Pi API → mạng → Groq → phản hồi JSON. Không tính SSH hay nhập câu hỏi. 10 health calls độc lập. Nguồn số liệu cụ thể: [CSV](./benchmark-2026-12-05.csv) và file benchmark JSON giữ trong bộ bàn giao ngoại tuyến.

**Giới hạn:** chỉ n=9 trên một kết nối; 100% không phải tỷ lệ thành công dài hạn hoặc SLA; chưa đo TTFT, token thực tế, công suất bằng wattmeter, độ trễ tải đồng thời, hay reboot toàn phần.

## Dự toán chi phí (ước lượng, không phải hóa đơn)

- Free Plan Groq: **0 phí token trong hạn mức của tài khoản**; hạn mức tham khảo cho GPT-OSS-20B: **30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD**. Hạn mức có thể thay đổi.
- Trang Groq có **sự khác biệt đơn giá**: mục Supported Models trong kết quả tra cứu mới hiển thị 0.17 USD/1M input và 0.36 USD/1M output; trang model riêng hiển thị 0.075/0.30 USD. Dự toán bên dưới sử dụng **0.17/0.36 USD** (bảo thủ), chờ xác nhận trong tài khoản billing trước khi trả phí.
- Giả định 150 input + 150 output token/câu, 30 ngày, tỷ giá minh họa **26,100 VND/USD** (không phải tỷ giá ngân hàng thực trả).

| Số câu/ngày | Token/ngày (giả định) | USD/tháng nếu tính phí | VND/tháng (ước tính) |
|---:|---:|---:|---:|
| 50 | 15,000 | 0.11925 | 3,112 |
| 100 | 30,000 | 0.23850 | 6,225 |
| 500 | 150,000 | 1.19250 | 31,124 |

- Điện 24/7: **giả định 2–5 W**, 30 ngày, EVN giá bình quân **2,159.9037 VND/kWh trước VAT** (hiệu lực 01/11/2026): **1.44–3.6 kWh/tháng** tương đương **3,110–7,776 VND/tháng**. Đây không phải hóa đơn điện hay phép đo watt.
- Dùng lại Pi, laptop, microSD, nguồn và thiết bị đang có: **0 VND mua mới để tiếp tục demo**. Giá tham khảo thay thế: microSD 16 GB ~110,000 VND; nguồn Pi 3 chính hãng ~300,000 VND. Không cộng giá Pi/màn hình sẵn có.

## Reproduce

Từ Fedora, SSH vào Pi rồi chạy:

```bash
ssh dungna@192.168.1.132
systemctl --user is-active raspi-research-demo.service
bash ~/.local/share/raspi3-research-agent/current/scripts/ask.sh "Giải thích MQTT trong 3 câu"
bash ~/.local/share/raspi3-research-agent/current/scripts/verify.sh --no-live
```

Gói release nguồn đã xác minh qua GitHub Actions ở commit merge PR #1 `38f08d89`, artifact `raspi3-qa-release`. Bộ PDF và snapshot benchmark được bàn giao riêng; **không commit API key hoặc local bearer token**. Bản Pi đang chạy b4d1b346 đã kiểm thử, main là squash merge nên SHA khác. Chưa reboot thiết bị để xác nhận persistence sau mất điện.

### Sources (checked 2026-12-05)

- https://console.groq.com/docs/rate-limits
- https://console.groq.com/docs/models
- https://console.groq.com/docs/model/openai/gpt-oss-20b
- https://www.evn.com.vn/d/vi-VN/news/EVN-thong-tin-ve-viec-thuc-hien-chinh-sach-gia-dien-tu-ngay-1112026-60-3557-510202
- https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- https://lephung.vn/san-pham/the-nho-sandisk-16gb-ultra-microsd-80mb-s-gn3mn
- https://raspberrypi.vn/san-pham/official-raspberry-pi-3-power-supply-nguon-chinh-hang-cho-raspberry-pi-3
