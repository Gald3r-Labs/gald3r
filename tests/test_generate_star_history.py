from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
import generate_star_history as gsh  # noqa: E402


class TestGenerateStarHistory(unittest.TestCase):
    def test_format_count(self):
        self.assertEqual(gsh.format_count(0), "0")
        self.assertEqual(gsh.format_count(31), "31")
        self.assertEqual(gsh.format_count(1000), "1K")
        self.assertEqual(gsh.format_count(1250), "1.2K")
        self.assertEqual(gsh.format_count(87907), "87.9K")

    def test_zero_stars_renders_clean_svg(self):
        now = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)
        svg, key = gsh.render_svg("Gald3r-Labs/gald3r", [], as_of=now)
        self.assertIn("star-history-data-key:", svg)
        self.assertIn("★ 0", svg)
        self.assertIn("+0 last 30d", svg)
        self.assertEqual(len(key), 24)

    def test_milestones_and_recent_30d_and_escaping(self):
        now = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)
        timestamps = [
            datetime(2026, 4, 1, 10, 0, tzinfo=timezone.utc),
            datetime(2026, 12, 10, 10, 0, tzinfo=timezone.utc),
            datetime(2026, 12, 26, 15, 0, tzinfo=timezone.utc),
        ]
        milestones = [{
            "date": datetime(2026, 12, 26, 12, 0, tzinfo=timezone.utc),
            "label": "v6.6 <Launch>",
            "sub": "Dec 26",
        }]
        svg, _ = gsh.render_svg("Gald3r-Labs/gald3r", timestamps, milestones=milestones, as_of=now)
        self.assertIn("★ 3", svg)
        self.assertIn("+2 last 30d", svg)
        self.assertIn("v6.6 &lt;Launch&gt;", svg)
        self.assertNotIn("<Launch>", svg)

    def test_cli_skips_write_when_data_key_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            fixture = tmp_path / "stars.json"
            milestones = tmp_path / "milestones.json"
            output = tmp_path / "star-history.svg"
            fixture.write_text(json.dumps([
                {"starred_at": "2026-12-01T10:00:00Z"},
                {"starred_at": "2026-12-26T10:00:00Z"},
            ]), encoding="utf-8")
            milestones.write_text("[]", encoding="utf-8")

            rc1 = gsh.main([
                "--repo", "Gald3r-Labs/gald3r",
                "--from-json", str(fixture),
                "--milestones", str(milestones),
                "--output", str(output),
            ])
            self.assertEqual(rc1, 0)
            first_bytes = output.read_text(encoding="utf-8")
            self.assertIn("★ 2", first_bytes)

            # Second run with identical inputs leaves output unchanged.
            rc2 = gsh.main([
                "--repo", "Gald3r-Labs/gald3r",
                "--from-json", str(fixture),
                "--milestones", str(milestones),
                "--output", str(output),
            ])
            self.assertEqual(rc2, 0)
            self.assertEqual(output.read_text(encoding="utf-8"), first_bytes)


if __name__ == "__main__":
    unittest.main()
