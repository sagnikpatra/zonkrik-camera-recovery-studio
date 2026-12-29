import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from recovery_history import history, select, export
from recovery_logging import fixed_folder


class HistoryTests(unittest.TestCase):
    def test_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, data in [('A', '{"status":"complete","complete":true,"validated_count":2}'),
                               ('B', '{"status":"partial"}'), ('C', '{')]:
                (root / name).mkdir()
                (root / name / 'recovery_report.json').write_text(data)
            log = Mock()
            rows = history(root, log)
            log.exception.assert_called_once()
            self.assertEqual(len(select(rows, '', True)), 2)
            self.assertEqual(select(rows, 'COMPLETE', False)[0][2], 2)
            self.assertEqual(rows[0][1], 'unreadable')

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / 'history.csv'
            export(file, [('=A1', 'partial')])
            with file.open(encoding='utf-8-sig') as stream:
                self.assertEqual(list(csv.reader(stream))[1][0], "'=A1")
            with self.assertRaises(FileExistsError):
                export(file, [])

    def test_destination(self):
        self.assertFalse(fixed_folder('relative'))
        with patch('recovery_logging.ctypes.windll.kernel32.GetDriveTypeW', return_value=5):
            self.assertFalse(fixed_folder(Path.cwd()))
        self.assertTrue(fixed_folder(Path.cwd()))
