# MONITORING & CENTRALIZED LOG MANAGEMENT (NOC & SOC)

> **Phân hệ NOC (Hiệu năng mạng):** SNMPv2c (ACL 99) + SNMP Exporter + Prometheus + Grafana 11  
> **Phân hệ SOC (An toàn thông tin):** Wazuh SIEM v4.14.9 All-in-One + Agents + Cisco Syslog + Telegram Bot

---

## 📂 Cấu trúc thư mục

```text
monitoring/
├── README.md                     # Tài liệu hướng dẫn cấu hình NOC & SOC
├── snmp/                         # Phân hệ NOC (giám sát phần cứng & lưu lượng thiết bị Cisco)
│   ├── auths.yml                 # Cấu hình SNMPv2c & OID Cisco CPU/RAM/ASAv (max_repetitions: 5)
│   ├── prometheus.yml            # Cấu hình Prometheus scrape 4 thiết bị (10.10.10.1 – .4)
│   └── grafana-dashboard.json    # Dashboard JSON chuẩn Grafana 11 (UP/DOWN, CPU, RAM, Traffic, Ports)
├── wazuh/                        # Phân hệ SOC (Wazuh SIEM Manager)
│   └── ossec.conf                # Cấu hình Wazuh Manager, localfile và Telegram integration (đã ẩn token)
└── alerts/                       # Tự động hóa cảnh báo
    └── custom-telegram.py        # Script Python đẩy cảnh báo khẩn cấp tới Telegram Bot
```

---

## ⚙️ 1. Phân hệ NOC – SNMPv2c + Prometheus + Grafana 11

### Thiết bị được giám sát (Mạng quản trị VLAN 10 – `10.10.10.0/24`)
- `10.10.10.1` — `asav-0` (Cisco ASAv Firewall, sử dụng module `cisco_asa` với `max_repetitions: 5`)
- `10.10.10.2` — `CORE_SW` (Cisco Switch lõi)
- `10.10.10.3` — `ACCESS-SW1` (Cisco Switch phân vùng quản trị/người dùng)
- `10.10.10.4` — `ACCESS_SW2` (Cisco Switch truy cập & Port Security)

### Cách nạp Dashboard Grafana
1. Mở Grafana tại `http://localhost:3000` (`admin` / `admin`), kết nối Data Source Prometheus tại `http://localhost:9090`.
2. Vào **Dashboards ➔ New ➔ Import**, nạp tệp [`snmp/grafana-dashboard.json`](snmp/grafana-dashboard.json).

---

## 🛡️ 2. Phân hệ SOC – Wazuh SIEM & Cảnh báo Telegram

### Triển khai Script cảnh báo Telegram (`alerts/custom-telegram.py`)
1. Sao chép script vào `/var/ossec/integrations/custom-telegram` trên máy chủ Wazuh:
   ```bash
   sudo chown root:wazuh /var/ossec/integrations/custom-telegram
   sudo chmod 750 /var/ossec/integrations/custom-telegram
   ```
2. Cấu hình khối `<integration>` trong `/var/ossec/etc/ossec.conf` *(thay `<TELEGRAM_CHAT_ID>` và `<BOT_TOKEN>` bằng giá trị thực tế trên máy chủ; không đưa token thật vào Git)*:
   ```xml
   <integration>
     <name>custom-telegram</name>
     <hook_url><TELEGRAM_CHAT_ID></hook_url>
     <api_key><BOT_TOKEN></api_key>
     <level>7</level>
     <alert_format>json</alert_format>
   </integration>
   ```
3. Kiểm tra và khởi động lại dịch vụ:
   ```bash
   sudo /var/ossec/bin/wazuh-analysisd -t
   sudo systemctl restart wazuh-manager
   ```
