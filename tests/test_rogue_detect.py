from modules.rogue_detect import detect_rogue_aps, format_rogue_alerts


def test_detects_evil_twin_encryption_mismatch():
    nets = [
        {"essid": "CorpWiFi", "bssid": "AA:BB:CC:11:22:33", "privacy": "WPA2", "vendor": "Cisco"},
        {"essid": "CorpWiFi", "bssid": "DD:EE:FF:44:55:66", "privacy": "OPN", "vendor": "Unknown"},
    ]
    alerts = detect_rogue_aps(nets)
    assert len(alerts) == 1
    assert alerts[0]["severity"] == "HIGH"
    assert alerts[0]["essid"] == "CorpWiFi"


def test_detects_vendor_mismatch_medium():
    nets = [
        {"essid": "OfficeNet", "bssid": "AA:BB:CC:11:22:33", "privacy": "WPA2", "vendor": "Cisco"},
        {"essid": "OfficeNet", "bssid": "11:22:33:44:55:66", "privacy": "WPA2", "vendor": "TP-Link"},
    ]
    alerts = detect_rogue_aps(nets)
    assert len(alerts) == 1
    assert alerts[0]["severity"] == "MEDIUM"


def test_ignores_consistent_mesh_and_hidden_essids():
    nets = [
        {"essid": "MeshHome", "bssid": "AA:BB:CC:11:22:33", "privacy": "WPA2", "vendor": "Netgear"},
        {"essid": "MeshHome", "bssid": "AA:BB:CC:11:22:34", "privacy": "WPA2", "vendor": "Netgear"},
        {"essid": "(hidden)", "bssid": "11:11:11:11:11:11", "privacy": "OPN", "vendor": "Unknown"},
        {"essid": "(hidden)", "bssid": "22:22:22:22:22:22", "privacy": "WPA2", "vendor": "Cisco"},
    ]
    assert detect_rogue_aps(nets) == []
    formatted = format_rogue_alerts([])
    assert "No Rogue AP" in formatted[0]
