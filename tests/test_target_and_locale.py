import contextlib
import io
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import target
from vinek_missions.cli import connect, SEED


class TargetTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = patch.dict(os.environ, {'XDG_STATE_HOME': self.tmp.name})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def invoke(self, args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            target.main(args)
        return out.getvalue()

    def test_set_show_clear_persistence(self):
        self.invoke(['192.0.2.10', 'Laboratorio'])
        self.assertEqual(target.read_target()['name'], 'Laboratorio')
        self.assertEqual(self.invoke(['--address']).strip(), '192.0.2.10')
        self.assertIn('Laboratorio', self.invoke(['--prompt']))
        self.assertEqual(target.state_path().stat().st_mode & 0o777, 0o600)
        self.invoke(['--clear'])
        self.assertEqual(self.invoke(['--prompt']), '')
        self.assertEqual(target.read_target(), {})

    def test_ipv6_and_domain(self):
        self.assertEqual(target.validate('2001:db8::1')['address'], '2001:db8::1')
        self.assertEqual(target.validate('LAB.example.')['address'], 'lab.example')

    def test_reject_invalid_and_shell_markup(self):
        for value in ('999.1.2.3', '-abc', '$(id)', 'a;b', 'https://example.com', 'a:80', '<b>x</b>', ''):
            with self.subTest(value=value), self.assertRaises(ValueError):
                target.validate(value)
        for label in ('<b>x</b>', '[x](red)', 'a\nb', '`id`'):
            with self.assertRaises(ValueError):
                target.validate('127.0.0.1', label)

    def test_corrupt_state_is_quiet(self):
        target.state_path().parent.mkdir(parents=True)
        target.state_path().write_text('{bad')
        self.assertEqual(self.invoke(['--prompt']), '')


class TranslationTests(unittest.TestCase):
    def test_legacy_migration_preserves_ids_history_and_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'missions.db'
            db = connect(path)
            seed = json.loads(SEED.read_text())[0]
            db.execute('UPDATE missions SET title=?,description=? WHERE id=1',
                       (seed['legacy_title'], 'Original English description'))
            db.execute("INSERT INTO activity(mission_id,state,created_at) VALUES(1,'completed','test')")
            db.commit(); db.close()
            db = connect(path)
            self.assertEqual(db.execute('SELECT title FROM missions WHERE id=1').fetchone()[0], seed['title'])
            self.assertEqual(db.execute('SELECT mission_id FROM activity').fetchone()[0], 1)
            count = db.execute('SELECT count(*) FROM missions').fetchone()[0]
            db.close()
            backup = sqlite3.connect(path.with_suffix('.pre-es.db'))
            self.assertEqual(backup.execute('SELECT title FROM missions WHERE id=1').fetchone()[0], seed['legacy_title'])
            backup.close()
            db = connect(path)
            self.assertEqual(db.execute('SELECT count(*) FROM missions').fetchone()[0], count)
            db.close()


class LauncherTests(unittest.TestCase):
    def test_rofi_parses_modes_and_icons_separately(self):
        import shutil
        if not shutil.which('rofi'):
            self.skipTest('Rofi no instalado')
        result = subprocess.run(['rofi', '-no-config', '-theme', str(ROOT/'config/rofi/nightfall.rasi'), '-dump-config'],
                                capture_output=True, text=True, timeout=5, check=True)
        self.assertIn('\tmodes: "drun,run";\n', result.stdout)
        self.assertIn('\tshow-icons: true;\n', result.stdout)
        self.assertIn('\ticon-theme: "Papirus-Dark";\n', result.stdout)
