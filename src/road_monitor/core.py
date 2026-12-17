"""Core of ARA 1070 Road Monitor: segments, saturation, status and alerts.

Local and private: it only analyses segment indicators the user provides.
It does not fetch official traffic data and does not replace the road
authority, the Federal Highway Police (PRF), concessionaires or official
emergency channels.
"""
import math
from collections import Counter
from xml.sax.saxutils import escape

FIELDS = ("km_start", "km_end", "flow_vph", "capacity_vph", "pavement_score",
          "incidents", "avg_speed_kmh", "speed_limit_kmh")
SEVERITIES = ("low", "medium", "high", "critical")
STATUSES = ("free", "slow", "congested", "critical")


def _num(seg, field):
    value = seg.get(field)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"segment {seg.get('name')!r}: {field} must be a number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"segment {seg.get('name')!r}: {field} must be finite")
    return value


def validate(segments):
    if not isinstance(segments, list) or not segments:
        raise ValueError("no segments")
    for seg in segments:
        if not isinstance(seg, dict):
            raise ValueError("segment must be an object")
        if not str(seg.get("name") or "").strip():
            raise ValueError("segment without name")
        v = {f: _num(seg, f) for f in FIELDS}
        if v["km_start"] < 0 or v["km_end"] <= v["km_start"]:
            raise ValueError(f"{seg['name']}: km_end must be greater than km_start >= 0")
        if v["flow_vph"] < 0:
            raise ValueError(f"{seg['name']}: flow_vph must be >= 0")
        if v["capacity_vph"] <= 0:
            raise ValueError(f"{seg['name']}: capacity_vph must be > 0")
        if not 0 <= v["pavement_score"] <= 100:
            raise ValueError(f"{seg['name']}: pavement_score must be between 0 and 100")
        if v["incidents"] < 0 or v["incidents"] != int(v["incidents"]):
            raise ValueError(f"{seg['name']}: incidents must be an integer >= 0")
        if v["avg_speed_kmh"] < 0:
            raise ValueError(f"{seg['name']}: avg_speed_kmh must be >= 0")
        if v["speed_limit_kmh"] <= 0:
            raise ValueError(f"{seg['name']}: speed_limit_kmh must be > 0")


def status_for(saturation, speed_ratio):
    """Status from saturation (flow/capacity) and speed vs. the limit."""
    if saturation >= 1.0 or speed_ratio < 0.35:
        return "critical"
    if saturation >= 0.85 or speed_ratio < 0.55:
        return "congested"
    if saturation >= 0.65 or speed_ratio < 0.80:
        return "slow"
    return "free"


def _alerts_for(seg, saturation, speed_ratio):
    alerts = []
    name = seg["name"]
    if saturation >= 0.85:
        sev = "critical" if saturation >= 1.2 else "high" if saturation >= 1.0 else "medium"
        alerts.append({"segment": name, "code": "congestion", "severity": sev,
                       "value": round(saturation, 3)})
    if seg["pavement_score"] < 60:
        score = seg["pavement_score"]
        sev = "critical" if score < 30 else "high" if score < 45 else "medium"
        alerts.append({"segment": name, "code": "poor_pavement", "severity": sev,
                       "value": score})
    if seg["incidents"] >= 1:
        n = int(seg["incidents"])
        sev = "critical" if n >= 5 else "high" if n >= 3 else "medium" if n == 2 else "low"
        alerts.append({"segment": name, "code": "incidents", "severity": sev, "value": n})
    if speed_ratio < 0.55:
        sev = "critical" if speed_ratio < 0.25 else "high" if speed_ratio < 0.40 else "medium"
        alerts.append({"segment": name, "code": "low_speed", "severity": sev,
                       "value": seg["avg_speed_kmh"]})
    return alerts


def analyze(segments):
    validate(segments)
    enriched, alerts = [], []
    for seg in sorted(segments, key=lambda s: (float(s["km_start"]), float(s["km_end"]))):
        saturation = float(seg["flow_vph"]) / float(seg["capacity_vph"])
        speed_ratio = float(seg["avg_speed_kmh"]) / float(seg["speed_limit_kmh"])
        row = dict(seg)
        row["length_km"] = round(float(seg["km_end"]) - float(seg["km_start"]), 2)
        row["saturation"] = round(saturation, 4)
        row["speed_ratio"] = round(speed_ratio, 4)
        row["status"] = status_for(saturation, speed_ratio)
        enriched.append(row)
        alerts.extend(_alerts_for(seg, saturation, speed_ratio))
    total_km = round(sum(r["length_km"] for r in enriched), 2)
    weighted = round(
        sum(r["saturation"] * r["length_km"] for r in enriched) / total_km, 4) if total_km else 0.0
    worst = max(enriched, key=lambda r: r["saturation"])
    by_severity = Counter(a["severity"] for a in alerts)
    by_status = Counter(r["status"] for r in enriched)
    return {
        "agent": "ara1070", "date": "2026-12-17",
        "count": len(enriched), "total_km": total_km,
        "weighted_saturation": weighted,
        "worst_segment": worst["name"], "worst_saturation": worst["saturation"],
        "total_incidents": sum(int(r["incidents"]) for r in enriched),
        "alerts_by_severity": {s: by_severity.get(s, 0) for s in SEVERITIES},
        "status_counts": {s: by_status.get(s, 0) for s in STATUSES},
        "segments": enriched, "alerts": alerts,
    }


def demo_segments():
    """Fictional fixed demo data (reference date 2026-12-17), fully offline."""
    return [
        {"name": "North Gate", "km_start": 0, "km_end": 18, "flow_vph": 1800,
         "capacity_vph": 3200, "pavement_score": 88, "incidents": 0,
         "avg_speed_kmh": 92, "speed_limit_kmh": 100},
        {"name": "River Bridge", "km_start": 18, "km_end": 34, "flow_vph": 2600,
         "capacity_vph": 3400, "pavement_score": 76, "incidents": 1,
         "avg_speed_kmh": 68, "speed_limit_kmh": 80},
        {"name": "Central Interchange", "km_start": 34, "km_end": 47, "flow_vph": 3900,
         "capacity_vph": 3600, "pavement_score": 58, "incidents": 3,
         "avg_speed_kmh": 34, "speed_limit_kmh": 80},
        {"name": "Hill Climb", "km_start": 47, "km_end": 72, "flow_vph": 2100,
         "capacity_vph": 2600, "pavement_score": 44, "incidents": 2,
         "avg_speed_kmh": 41, "speed_limit_kmh": 90},
        {"name": "Coastal Straight", "km_start": 72, "km_end": 105, "flow_vph": 1500,
         "capacity_vph": 3000, "pavement_score": 92, "incidents": 0,
         "avg_speed_kmh": 98, "speed_limit_kmh": 110},
        {"name": "Port Access", "km_start": 105, "km_end": 121, "flow_vph": 3350,
         "capacity_vph": 2800, "pavement_score": 35, "incidents": 6,
         "avg_speed_kmh": 16, "speed_limit_kmh": 60},
    ]


STATUS_COLORS = {"free": "#d4f542", "slow": "#facc15",
                 "congested": "#fb923c", "critical": "#f87171"}


def chart_svg(segments):
    """Deterministic saturation-per-segment chart with status thresholds."""
    s = analyze(segments)
    rows = s["segments"]
    width, left, plot = 920, 230, 560
    height = 120 + len(rows) * 56
    scale = plot / 1.4  # saturation axis 0..1.4
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           'role="img" aria-label="Saturation by road segment">',
           f'<rect width="{width}" height="{height}" fill="#0a0f0a"/>',
           '<text x="36" y="44" font-family="monospace" font-size="24" font-weight="700" '
           'fill="#f4ffd6">ARA 1070 — Saturation by segment (flow / capacity)</text>']
    for threshold, label in ((0.65, "slow 0.65"), (0.85, "congested 0.85"), (1.0, "critical 1.00")):
        x = left + threshold * scale
        out.append(f'<line x1="{x:.1f}" y1="66" x2="{x:.1f}" y2="{height - 34}" '
                   'stroke="#d4f542" stroke-width="1.5" stroke-dasharray="6 6" opacity="0.65"/>')
        out.append(f'<text x="{x - 34:.1f}" y="{height - 12}" font-family="monospace" '
                   f'font-size="12" fill="#d4f542">{label}</text>')
    for i, r in enumerate(rows):
        y = 82 + i * 56
        bar = min(r["saturation"], 1.4) * scale
        out.append(f'<text x="36" y="{y + 22}" font-family="monospace" font-size="14" '
                   f'fill="#e7f5c8">{escape(str(r["name"]))}</text>')
        out.append(f'<rect x="{left}" y="{y}" width="{plot}" height="30" rx="9" fill="#ffffff" opacity="0.08"/>')
        out.append(f'<rect x="{left}" y="{y}" width="{bar:.1f}" height="30" rx="9" '
                   f'fill="{STATUS_COLORS[r["status"]]}"/>')
        out.append(f'<text x="{left + plot + 14}" y="{y + 22}" font-family="monospace" '
                   f'font-size="14" fill="#f4ffd6">{r["saturation"]:.2f} · {r["status"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
