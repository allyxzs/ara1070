import argparse, json, sys
from .core import analyze, chart_svg, demo_segments
from .server import serve

TEXT = {
    "en": {"title": "ARA 1070 — Road Monitor (demo, 2026-12-17)",
           "free": "free", "slow": "slow", "congested": "congested", "critical": "critical",
           "summary": "{count} segments · {total_km} km · weighted saturation {weighted_saturation} · "
                      "worst: {worst_segment} ({worst_saturation}) · alerts {alert_counts}"},
    "pt": {"title": "ARA 1070 — Monitor de Estradas (demo, 2026-12-17)",
           "free": "livre", "slow": "lento", "congested": "congestionado", "critical": "crítico",
           "summary": "{count} trechos · {total_km} km · saturação média ponderada {weighted_saturation} · "
                      "pior: {worst_segment} ({worst_saturation}) · alertas {alert_counts}"},
    "es": {"title": "ARA 1070 — Monitor de Carreteras (demo, 2026-12-17)",
           "free": "libre", "slow": "lento", "congested": "congestionado", "critical": "crítico",
           "summary": "{count} tramos · {total_km} km · saturación media ponderada {weighted_saturation} · "
                      "peor: {worst_segment} ({worst_saturation}) · alertas {alert_counts}"},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for s in summary["segments"]:
        print(f"- {s['name']:<22} km {float(s['km_start']):>5.0f}-{float(s['km_end']):<5.0f} "
              f"sat {s['saturation']:.2f}  {t[s['status']]:<13} "
              f"{float(s['avg_speed_kmh']):.0f}/{float(s['speed_limit_kmh']):.0f} km/h  "
              f"pav {float(s['pavement_score']):.0f}  inc {int(s['incidents'])}")
    alerts = ", ".join(f"{k}={v}" for k, v in summary["alerts_by_severity"].items())
    print(t["summary"].format(alert_counts=alerts, **summary))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1070 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1070")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "monitor", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(demo_segments()), a.lang); return 0
        if a.cmd == "monitor":
            if not a.arg:
                print("usage: ara1070 monitor exemplo/trechos.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                data = json.load(f)
            show(analyze(data["segments"]), a.lang); return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg(demo_segments()))
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 2
