<div align="center">

<img src="docs/banner.svg" alt="wifi-audit-tool" width="740" />

[![CI](https://github.com/trmxvibs/wifi-audit-tool/actions/workflows/python-app.yml/badge.svg)](https://github.com/trmxvibs/wifi-audit-tool/actions/workflows/python-app.yml)
[![Tests](https://img.shields.io/badge/Pytest-45%20Passing-10b981?style=flat-square&logo=pytest&logoColor=white)](tests/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-22d3ee?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Stars](https://img.shields.io/github/stars/trmxvibs/wifi-audit-tool?style=flat-square&color=34d399)](https://github.com/trmxvibs/wifi-audit-tool/stargazers)

**WiFi Auditing · Evil Twin Detection · Multi-OS Offline CSV Analyzer**

[🌐 Try Live Web Analyzer](https://trmxvibs.github.io/wifi-audit-tool/) · [📸 Screenshots](#-screenshots) · [🧪 Real Data Test](#-real-data-test-input--output) · [💻 Multi-OS Setup](#-multi-os-setup)

</div>

---

### ✨ What Makes It Special
- **Live Capture (Linux/Kali):** Interactive `airodump-ng` view, timed structured scans, handshake capture & auto-restore managed mode on exit.
- **Evil Twin / Rogue AP Guard:** Flags same-`ESSID` BSSIDs with mixed encryption (`WPA2` vs `OPN`/`WEP`) or vendor mismatches.
- **Zero-Hardware Offline Mode:** Run `--analyze-csv` on **Windows, macOS, Termux, or Browser** without root.
- **Clean Reports:** Export **HTML**, **JSON**, or **CSV** + track scan diffs across runs.

---

### 📸 Screenshots

<table>
  <tr>
    <td align="center" width="55%">
      <b>Browser CSV &amp; Evil Twin Analyzer (<code>docs/</code>)</b><br /><br />
      <img src="docs/screenshots/web_analyzer.png" alt="Web Analyzer" width="100%" />
    </td>
    <td align="center" width="45%">
      <b>Generated HTML Audit Report</b><br /><br />
      <img src="docs/screenshots/html_report.png" alt="HTML Report" width="100%" />
    </td>
  </tr>
</table>

---

### 🧪 Real Data Test (Input &amp; Output)

<details open>
<summary><b>1. Real <code>airodump-ng</code> CSV Input (<code>tests/fixtures/sample_scan-01.csv</code>)</b></summary>

```csv
BSSID, First time seen, Last time seen, channel, Speed, Privacy, Cipher, Authentication, Power, # beacons, # IV, LAN IP, ID-length, ESSID, Key
00:11:22:33:44:55, 2026-01-01 10:00:00, 2026-01-01 10:05:00,  6, 54, WPA2, CCMP, PSK, -45, 120, 0, 0.0.0.0, 9, HomeNetwork,
AA:BB:CC:DD:EE:FF, 2026-01-01 10:00:00, 2026-01-01 10:05:00, 11, 54, OPN,  ,     ,    -60,  30, 0, 0.0.0.0, 8, FreeWiFi,
11:22:33:44:55:66, 2026-01-01 10:00:00, 2026-01-01 10:05:00,  1, 54, WEP,  WEP,  ,    -70,  15, 0, 0.0.0.0, 7, OldRouter,
```

</details>

<details open>
<summary><b>2. Verified CLI Output + Report Generation</b></summary>

```text
$ python wifi_audit.py --analyze-csv tests/fixtures/sample_scan-01.csv --export report.html

Security Recommendations:
- [HIGH] FreeWiFi is an OPEN network (no encryption) — traffic is readable by anyone nearby.
- [HIGH] OldRouter uses WEP — broken since ~2005, crackable in minutes.
Parsed 3 network(s) from tests\fixtures\sample_scan-01.csv
[✓] No Rogue AP / Evil Twin anomalies detected.
HTML report saved to report.html
```

</details>

<details>
<summary><b>3. Full Test Suite Proof (<code>45/45</code> Passing · <code>0</code> Lint Errors)</b></summary>

```text
$ python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
0

$ python -m pytest -v
============================= 45 passed in 0.39s ==============================
```

</details>

---

### 💻 Multi-OS Setup

<details>
<summary><b>🐧 Kali Linux / Ubuntu / Debian (Live + Offline)</b></summary>

```bash
sudo apt update && sudo apt install -y aircrack-ng iw iproute2 python3 python3-pip git
git clone https://github.com/trmxvibs/wifi-audit-tool.git && cd wifi-audit-tool
pip install -e .
sudo python3 wifi_audit.py          # Interactive menu
sudo python3 wifi_audit.py --scan-duration 20 --iface wlan0 --export audit.html
```

</details>

<details>
<summary><b>🪟 Windows 10 / 11 (Offline Audit + WSL2)</b></summary>

```powershell
git clone https://github.com/trmxvibs/wifi-audit-tool.git; cd wifi-audit-tool
pip install -e .
wifi-audit --analyze-csv tests\fixtures\sample_scan-01.csv --export report.html
```
*(For live WiFi capture on Windows, use **WSL2** with USB passthrough via `usbipd`.)*

</details>

<details>
<summary><b>📱 Termux (Android — Rooted &amp; Non-Rooted)</b></summary>

```bash
# Non-rooted (Offline CSV Analysis)
pkg update && pkg install -y python git
git clone https://github.com/trmxvibs/wifi-audit-tool.git && cd wifi-audit-tool
pip install -e . && wifi-audit --analyze-csv tests/fixtures/sample_scan-01.csv

# Rooted (Live Capture with external adapter)
pkg install -y root-repo && pkg install -y aircrack-ng iw tsu
sudo python3 wifi_audit.py
```

</details>

<details>
<summary><b>🍎 macOS &amp; 🌐 Zero-Install Browser</b></summary>

```bash
git clone https://github.com/trmxvibs/wifi-audit-tool.git && cd wifi-audit-tool
pip3 install -e . && wifi-audit --analyze-csv tests/fixtures/sample_scan-01.csv
```
Or use the zero-install **[GitHub Pages Web Analyzer](https://trmxvibs.github.io/wifi-audit-tool/)**.

</details>

---

<div align="center">
  <b>Lokesh Kumar (@trmxvibs)</b> · <a href="https://trmxvibs.github.io/">Portfolio</a> · <a href="https://github.com/trmxvibs">GitHub</a> · <a href="https://www.youtube.com/@trmxvibs">YouTube</a><br />
  <sub>⚠️ For authorized security testing and educational research only.</sub>
</div>
