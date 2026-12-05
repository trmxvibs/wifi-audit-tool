from collections import defaultdict


def detect_rogue_aps(networks):
    """
    Detect potential Evil Twin / Rogue APs by grouping non-hidden ESSIDs.
    Flags:
      - HIGH: Same ESSID with mixed security (e.g. WPA2 alongside OPN/WEP).
      - MEDIUM: Same ESSID broadcast by multiple distinct hardware vendors.
    """
    by_essid = defaultdict(list)
    for net in networks or []:
        essid = (net.get("essid") or "").strip()
        if not essid or essid == "(hidden)":
            continue
        by_essid[essid].append(net)

    alerts = []
    for essid, group in by_essid.items():
        if len(group) < 2:
            continue

        privacies = {((n.get("privacy") or "").strip().upper() or "UNKNOWN") for n in group}
        vendors = {((n.get("vendor") or "").strip() or "Unknown") for n in group}
        bssids = [n.get("bssid", "?") for n in group]

        has_weak = any(p in {"OPN", "OPEN", "WEP", ""} for p in privacies)
        has_strong = any("WPA" in p for p in privacies)

        if len(privacies) > 1 and has_weak and has_strong:
            alerts.append({
                "severity": "HIGH",
                "essid": essid,
                "bssids": bssids,
                "reason": f"Encryption mismatch across BSSIDs ({', '.join(sorted(privacies))}) — possible Evil Twin.",
            })
        elif len(vendors - {"Unknown"}) > 1:
            alerts.append({
                "severity": "MEDIUM",
                "essid": essid,
                "bssids": bssids,
                "reason": f"Multiple hardware vendors for same ESSID ({', '.join(sorted(vendors))}).",
            })

    return alerts


def format_rogue_alerts(alerts):
    """Format rogue AP alerts as human-readable terminal lines."""
    if not alerts:
        return ["[✓] No Rogue AP / Evil Twin anomalies detected."]
    lines = [f"[!] {len(alerts)} Rogue AP / Evil Twin alert(s) detected:"]
    for a in alerts:
        lines.append(
            f"  [{a['severity']}] ESSID='{a['essid']}' | BSSIDs={', '.join(a['bssids'])} — {a['reason']}"
        )
    return lines
