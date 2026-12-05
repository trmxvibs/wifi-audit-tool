<div align="center">

<img src="docs/banner.svg" alt="wifi-audit-tool Banner" width="760" />

[![CI](https://github.com/trmxvibs/wifi-audit-tool/actions/workflows/python-app.yml/badge.svg)](https://github.com/trmxvibs/wifi-audit-tool/actions/workflows/python-app.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-34d399?style=for-the-badge&logo=python&logoColor=white&labelColor=0d131f)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-45%20Passing-10b981?style=for-the-badge&logo=pytest&logoColor=white&labelColor=0d131f)](#verification--proof)
[![Stars](https://img.shields.io/github/stars/trmxvibs/wifi-audit-tool?style=for-the-badge&color=22d3ee&labelColor=0d131f)](https://github.com/trmxvibs/wifi-audit-tool/stargazers)

**Wireless Auditing, Handshake Capture, Evil Twin Detection &amp; Multi-OS Offline CSV Analysis.**

[🌐 Web CSV Analyzer (GitHub Pages)](https://trmxvibs.github.io/wifi-audit-tool/) · [💻 Multi-OS Setup](#-multi-os-installation--usage) · [🧪 Verification &amp; Proof](#-verification--proof) · [👨‍💻 Author](#-author--ecosystem)

</div>

---

## ⚡ Overview &amp; Capabilities

**`wifi-audit-tool`** is a modular wireless security auditing toolkit built for **authorized penetration testing, lab learning, and defensive WiFi posture audits**.

| Feature | Description |
| :--- | :--- |
| **Live &amp; Timed Scanning** | Interactive `airodump-ng` view or structured timed CSV capture (`--scan-duration`) |
| **Evil Twin / Rogue AP Detector** | Detects same-`ESSID` BSSIDs with encryption mismatches (`WPA2` vs `OPN`/`WEP`) or hardware vendor mismatches (`modules/rogue_detect.py`) |
| **Offline CSV Audit (`--analyze-csv`)** | Parse &amp; audit any `airodump-ng` `.csv` capture on **Windows, macOS, Linux, or Termux** without root or monitor-mode hardware |
| **Vendor OUI Lookup** | Annotates BSSIDs with hardware manufacturer info (`utils/vendor.py`) |
| **Security Recommendations** | Flags `OPEN` and `WEP` networks with severity-sorted guidance (`utils/ai_helper.py`) |
| **History &amp; Scan Diff** | Persists scans in JSONL (`modules/history.py`) and compares new, missing, or changed APs (`modules/compare.py`) |
| **Safe Multi-Format Reports** | Exports **JSON**, **CSV**, and XSS-escaped **HTML** reports (`modules/report.py`) |
| **Auto-Restore Managed Mode** | Automatically restores your WiFi adapter to normal `managed` mode on exit or `Ctrl+C` |

---

## 💻 Multi-OS Installation &amp; Usage

### 1. Kali Linux / Ubuntu / Debian (Full Live + Offline Mode)
Live monitor-mode scanning requires root privileges and `aircrack-ng` suite:

```bash
# Install system dependencies
sudo apt update && sudo apt install -y aircrack-ng iw iproute2 python3 python3-pip git

# Clone & install wifi-audit-tool
git clone https://github.com/trmxvibs/wifi-audit-tool.git
cd wifi-audit-tool
pip install -e .

# Launch interactive menu (requires sudo for live capture)
sudo python3 wifi_audit.py

# Or run non-interactive timed scan + export HTML report
sudo python3 wifi_audit.py --scan-duration 20 --iface wlan0 --export audit_report.html
```

---

### 2. Windows 10 / 11 (Offline CSV Audit + Browser Analyzer)
Windows does not support `airodump-ng` raw monitor mode natively, so `wifi-audit-tool` safely detects Windows and runs **Offline CSV Audit** without crashing:

```powershell
git clone https://github.com/trmxvibs/wifi-audit-tool.git
cd wifi-audit-tool
pip install -e .

# Analyze an airodump-ng CSV capture & export HTML/JSON/CSV report
wifi-audit --analyze-csv tests\fixtures\sample_scan-01.csv --export report.html
```
*(Need live capture on Windows? Use **WSL2** with a USB WiFi adapter attached via `usbipd` + Kali/Ubuntu.)*

---

### 3. Termux (Android)
- **Non-Rooted Android:** Use offline CSV analysis or the browser analyzer:
  ```bash
  pkg update && pkg install -y python git
  git clone https://github.com/trmxvibs/wifi-audit-tool.git
  cd wifi-audit-tool
  pip install -e .
  wifi-audit --analyze-csv tests/fixtures/sample_scan-01.csv
  ```
- **Rooted Android (with external monitor-mode adapter):**
  ```bash
  pkg install -y root-repo && pkg install -y aircrack-ng iw tsu
  sudo python3 wifi_audit.py
  ```

---

### 4. macOS (Offline CSV Audit + Browser Analyzer)
```bash
git clone https://github.com/trmxvibs/wifi-audit-tool.git
cd wifi-audit-tool
pip3 install -e .
wifi-audit --analyze-csv tests/fixtures/sample_scan-01.csv --export report.json
```

---

### 5. GitHub Pages Browser Analyzer (Zero Install)
Open **[https://trmxvibs.github.io/wifi-audit-tool/](https://trmxvibs.github.io/wifi-audit-tool/)** in any browser to paste or upload an `airodump-ng` CSV and detect `OPEN`/`WEP` risks + **Evil Twin / Rogue APs** 100% locally (zero server uploads).

---

## 🎛️ CLI Flags &amp; Interactive Menu

### CLI Flags
| Flag | Description |
| :--- | :--- |
| `--analyze-csv <PATH>` | Analyze an existing `airodump-ng` CSV offline (works on all OSes without root) |
| `--scan-duration <SEC>` | Run a non-interactive timed live scan for `<SEC>` seconds, analyze, and exit |
| `--iface <IFACE>` | Wireless interface name (auto-detected if omitted) |
| `--export <PATH>` | Export report to `.html`, `.json`, or `.csv` |

### Interactive Menu (`sudo python3 wifi_audit.py`)
1. Scan WiFi Networks (live `airodump-ng` view)
2. Timed Scan + Security Analysis + Rogue AP Check
3. Capture Handshake
4. Vulnerability Report / Crack
5. View Scan History (persisted in JSONL)
6. Export Last Scan Report (`JSON` / `HTML` / `CSV`)
7. Compare Last Scan to Previous Scan
8. Configure Defaults (interface, duration, format)
9. Guidelines &amp; Help
10. Exit (auto-restores managed mode)

---

## 🧪 Verification &amp; Proof

### 1. Lint &amp; Syntax Check (`flake8`)
```text
$ python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
0
```

### 2. Full Automated Test Suite (`45/45` Passing)
```text
$ python -m pytest -v
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-8.4.2
rootdir: D:\wifi-audit-tool
configfile: pyproject.toml
testpaths: tests
collecting ... collected 45 items
...
tests/test_rogue_detect.py::test_detects_evil_twin_encryption_mismatch PASSED
tests/test_rogue_detect.py::test_detects_vendor_mismatch_medium PASSED
tests/test_rogue_detect.py::test_ignores_consistent_mesh_and_hidden_essids PASSED
...
============================= 45 passed in 0.39s ==============================
```

### 3. Live Offline CSV Audit Proof (`tests/fixtures/sample_scan-01.csv`)
```text
$ python wifi_audit.py --analyze-csv tests/fixtures/sample_scan-01.csv

Security Recommendations:
- [HIGH] FreeWiFi is an OPEN network (no encryption) — traffic is readable by anyone nearby.
- [HIGH] OldRouter uses WEP — broken since ~2005, crackable in minutes.
Parsed 3 network(s) from tests/fixtures/sample_scan-01.csv
[✓] No Rogue AP / Evil Twin anomalies detected.
```

---

## 👨‍💻 Author &amp; Ecosystem

**Lokesh Kumar (`@trmxvibs`)** — Security Researcher &amp; CLI Automation Architect (India).

- 🌐 **Portfolio:** [trmxvibs.github.io](https://trmxvibs.github.io/)
- 💻 **GitHub:** [github.com/trmxvibs](https://github.com/trmxvibs)
- 📺 **YouTube:** [@trmxvibs](https://www.youtube.com/@trmxvibs)
- 🛠️ **More Tools:** [Tool-X](https://github.com/trmxvibs/Tool-X) · [NetSentry-Framework](https://github.com/trmxvibs/NetSentry-Framework) · [ip-tracker](https://github.com/trmxvibs/ip-tracker) · [pkgwrap](https://github.com/trmxvibs/pkgwrap)

---

## ⚠️ Disclaimer

> **For ethical hacking, learning, and authorized penetration testing only.**
> Never scan or capture traffic on networks you do not own or lack explicit written permission to test.
