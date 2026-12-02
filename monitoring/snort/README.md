# SNORT 3 – INTRUSION DETECTION SYSTEM (IDS)

## 1. Tổng quan

Triển khai Snort 3 trên Ubuntu 24.04 nhằm giám sát lưu lượng mạng và phát hiện các hoạt động đáng ngờ.

- Nền tảng: Ubuntu 24.04
- Công cụ: Snort 3.13.2.0
- Chế độ hoạt động: IDS (Passive)
- Giao diện giám sát: ens33
- Địa chỉ mạng nội bộ: 192.168.53.0/24

## 2. Cấu trúc thư mục

```text
snort/
├── config/
│   └── snort.lua
├── rules/
│   └── local.rules
├── screenshots/
└── README.md
```

## 3. Các luật phát hiện

| SID | Giao thức | Chức năng |
|---|---|---|
| 1000001 | ICMP | Phát hiện lưu lượng Ping |
| 1000002 | TCP/22 | Phát hiện kết nối SSH |

## 4. Kiểm tra cấu hình

```bash
sudo snort --daq-dir /usr/local/lib/daq_s3/lib/daq -T -c /usr/local/etc/snort/snort.lua -R /usr/local/etc/snort/rules/local.rules
```

Kết quả mong đợi: Snort successfully validated the configuration (with 0 warnings).

## 5. Khởi động IDS

```bash
sudo snort -q -i ens33 --daq-dir /usr/local/lib/daq_s3/lib/daq -c /usr/local/etc/snort/snort.lua -R /usr/local/etc/snort/rules/local.rules -A alert_fast
```

## 6. Kiểm thử

- ICMP: Sử dụng `ping -c 4 8.8.8.8` để tạo lưu lượng kiểm thử.
- SSH: Sử dụng `ssh localhost` để kiểm tra dịch vụ SSH. Lưu ý kết nối localhost sử dụng giao diện loopback `lo`, không phải `ens33`; cần giám sát đúng giao diện để xác nhận cảnh báo SSH.

## 7. Kết quả

- Đã cài đặt Snort 3 trên Ubuntu.
- Cấu hình Snort được xác thực thành công.
- Luật phát hiện ICMP đã được kiểm thử và xuất hiện cảnh báo.
- Luật SSH đã được tạo; kết quả phát hiện cần được xác nhận riêng.

## 8. Vai trò IDS

Snort hoạt động ở chế độ phát hiện thụ động, ghi nhận và cảnh báo các gói tin khớp với luật. IDS không tự động chặn lưu lượng mạng như IPS.
