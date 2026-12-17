import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from road_monitor.core import analyze, chart_svg, demo_segments, status_for
from road_monitor.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def seg(**kw):
    base = {"name": "S", "km_start": 0, "km_end": 10, "flow_vph": 500,
            "capacity_vph": 1000, "pavement_score": 90, "incidents": 0,
            "avg_speed_kmh": 90, "speed_limit_kmh": 100}
    base.update(kw)
    return base


class TestRoadMonitor(unittest.TestCase):
    def test_demo_summary(self):
        s = analyze(demo_segments())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["total_km"], 121.0)
        self.assertEqual(s["weighted_saturation"], 0.7626)
        self.assertEqual(s["worst_segment"], "Port Access")
        self.assertEqual(s["worst_saturation"], 1.1964)
        self.assertEqual(s["total_incidents"], 12)
        self.assertEqual(s["alerts_by_severity"],
                         {"low": 1, "medium": 4, "high": 6, "critical": 1})
        self.assertEqual(s["status_counts"],
                         {"free": 2, "slow": 1, "congested": 1, "critical": 2})
        self.assertEqual([r["name"] for r in s["segments"]][0], "North Gate")

    def test_saturation_and_status_thresholds(self):
        self.assertEqual(status_for(0.64, 0.9), "free")
        self.assertEqual(status_for(0.65, 0.9), "slow")
        self.assertEqual(status_for(0.5, 0.79), "slow")
        self.assertEqual(status_for(0.85, 0.9), "congested")
        self.assertEqual(status_for(0.5, 0.54), "congested")
        self.assertEqual(status_for(1.0, 0.9), "critical")
        self.assertEqual(status_for(0.5, 0.34), "critical")
        row = analyze([seg(flow_vph=750)])["segments"][0]
        self.assertEqual(row["saturation"], 0.75)
        self.assertEqual(row["length_km"], 10.0)

    def test_weighted_saturation_by_km(self):
        s = analyze([seg(name="A", km_end=10, flow_vph=1000),
                     seg(name="B", km_start=10, km_end=40, flow_vph=0)])
        self.assertEqual(s["weighted_saturation"], 0.25)
        self.assertEqual(s["worst_segment"], "A")

    def test_alerts_codes_and_severities(self):
        s = analyze([seg(flow_vph=1300, pavement_score=20, incidents=6,
                         avg_speed_kmh=10)])
        got = {(a["code"], a["severity"]) for a in s["alerts"]}
        self.assertEqual(got, {("congestion", "critical"), ("poor_pavement", "critical"),
                               ("incidents", "critical"), ("low_speed", "critical")})
        calm = analyze([seg()])
        self.assertEqual(calm["alerts"], [])
        mild = analyze([seg(incidents=1, pavement_score=59)])
        self.assertEqual({(a["code"], a["severity"]) for a in mild["alerts"]},
                         {("incidents", "low"), ("poor_pavement", "medium")})

    def test_validation_errors(self):
        for bad in ([], [seg(name="")], [seg(km_end=0)], [seg(km_start=-1)],
                    [seg(flow_vph=-1)], [seg(capacity_vph=0)],
                    [seg(pavement_score=101)], [seg(pavement_score=-1)],
                    [seg(incidents=-1)], [seg(incidents=1.5)],
                    [seg(avg_speed_kmh=-5)], [seg(speed_limit_kmh=0)],
                    [seg(flow_vph="fast")], [seg(flow_vph=float("inf"))],
                    [{"name": "X"}]):
            with self.assertRaises(ValueError, msg=str(bad)):
                analyze(bad)

    def test_chart_deterministic_with_thresholds(self):
        svg = chart_svg(demo_segments())
        self.assertEqual(svg, chart_svg(demo_segments()))
        for needle in ("Port Access", "slow 0.65", "congested 0.85", "critical 1.00"):
            self.assertIn(needle, svg)

    def test_trilingual_page(self):
        for needle in ("en:{", "pt:{", "es:{", "localStorage", "ara1070-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r"(\w+):\"", m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 35)
        for key in ("title", "stripes", "alertspanel", "alert_congestion",
                    "alert_poor_pavement", "sev_critical", "status_congested", "limits"):
            self.assertIn(key, blocks["en"])

    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "10700", "PRF"):
                self.assertIn(link, txt, f"{f}: {link}")

    def test_example_file_matches_demo(self):
        with open(os.path.join(ROOT, "exemplo/trechos.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["segments"], demo_segments())
        self.assertEqual(analyze(data["segments"])["count"], 6)


if __name__ == "__main__":
    unittest.main()
