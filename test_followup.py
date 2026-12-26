import unittest
from datetime import date
from io import StringIO
from followup import queue


class QueueTests(unittest.TestCase):
    def run_queue(self, data):
        return queue(StringIO("name,status,follow_up\n" + data), date(2026, 12, 26))

    def test_oldest_first_and_future_excluded(self):
        rows = self.run_queue("A,open,2026-12-26\nB,open,2026-12-25\nC,open,2026-12-27")
        self.assertEqual([name for _, name in rows], ["B", "A"])

    def test_closed_and_opted_out(self):
        self.assertEqual(self.run_queue("A,won,\nB,lost,\nC,opted_out,"), [])

    def test_bad_date(self):
        with self.assertRaisesRegex(ValueError, "Line 2"):
            self.run_queue("A,open,2026-02-30")

    def test_unknown_status(self):
        with self.assertRaises(ValueError):
            self.run_queue("A,unknown,2026-12-25")

    def test_missing_columns(self):
        with self.assertRaises(ValueError):
            queue(StringIO("name\nA"), date.today())
