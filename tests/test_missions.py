import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from vinek_missions.cli import CATEGORIES, choose, connect, main


class MissionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "missions.db"

    def tearDown(self):
        self.temp.cleanup()

    def test_seed_has_all_categories(self):
        conn = connect(self.db)
        found = {r[0] for r in conn.execute("SELECT DISTINCT category FROM missions")}
        self.assertEqual(found, set(CATEGORIES))
        conn.close()

    def test_daily_choice_is_stable(self):
        conn = connect(self.db)
        self.assertEqual(choose(conn, True)["id"], choose(conn, True)["id"])
        conn.close()

    def test_start_complete_history(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["start", "1"], self.db), 0)
            self.assertEqual(main(["complete", "1"], self.db), 0)
            self.assertEqual(main(["history"], self.db), 0)
        self.assertIn("Valida datos estructurados", output.getvalue())
        self.assertIn("completada", output.getvalue())

    def test_unknown_mission(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(["start", "does-not-exist"], self.db), 2)


if __name__ == "__main__":
    unittest.main()

