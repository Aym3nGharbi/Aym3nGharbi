import importlib.util
import unittest
from datetime import datetime, timezone
from pathlib import Path

path = Path(__file__).resolve().parent.parent / 'scripts' / 'update_activity.py'
spec = importlib.util.spec_from_file_location('activity', path)
activity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(activity)


class ActivityTests(unittest.TestCase):
    def test_zero_counts_render_without_division_error(self):
        self.assertEqual(activity.percentages([0, 0, 0, 0]), [0, 0, 0, 0])
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        svg = activity.render([0, 0, 0, 0], now, now)
        self.assertIn('No public activity', svg)
        self.assertIn('activity-counts: 0,0,0,0', svg)

    def test_four_category_shares_and_axis_order(self):
        self.assertEqual(activity.percentages([1, 1, 2, 6]), [10, 10, 20, 60])
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        svg = activity.render([1, 1, 2, 6], now, now)
        self.assertIn('250.0,179.5 260.5,190.0 250.0,211.0 187.0,190.0', svg)
        self.assertIn('6 · 60.0%', svg)

    def test_restricted_contributions_are_rejected(self):
        from unittest.mock import patch, MagicMock
        import io, json
        payload = {'data': {'user': {'contributionsCollection': {
            'restrictedContributionsCount': 1,
            **{name: 0 for name in activity.FIELDS}}}}}
        response = MagicMock()
        response.__enter__.return_value = io.BytesIO(json.dumps(payload).encode())
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        with patch.object(activity.urllib.request, 'urlopen', return_value=response):
            with self.assertRaises(ValueError):
                activity.fetch_counts('example', now, now)

    def test_public_scope_guard(self):
        from unittest.mock import patch
        with patch.dict('os.environ', {'GITHUB_ACTIONS': 'false'}, clear=True):
            with self.assertRaises(RuntimeError):
                activity.main()


if __name__ == '__main__':
    unittest.main()
