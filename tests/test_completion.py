import json
from pathlib import Path
import tempfile
import unittest
from vinek_missions.cli import connect
from vinek_greeter.cli import parser, main
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

class CompletionTests(unittest.TestCase):
    def test_migration_preserves_history(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'missions.db'
            db = connect(path)
            db.execute("INSERT INTO activity(mission_id,state,created_at) VALUES(1,'started','test')")
            db.commit(); db.close()
            db = connect(path)
            self.assertEqual(db.execute('SELECT count(*) FROM activity').fetchone()[0], 1)
            self.assertEqual(db.execute("SELECT count(*) FROM missions WHERE category='Documentación técnica'").fetchone()[0], 1)
            db.close()

    def test_phrase_bank(self):
        phrases = json.loads((ROOT/'greeter/vinek_greeter/phrases.json').read_text())
        self.assertGreaterEqual(len(set(phrases)),40)

    def test_silent_does_not_invoke_mission(self):
        with patch('vinek_greeter.cli.daily_mission') as mission:
            self.assertEqual(main(['--silent']),0)
            mission.assert_not_called()

    def test_preview_options(self):
        opts = parser().parse_args(['--preview','--full'])
        self.assertTrue(opts.preview and opts.full)
