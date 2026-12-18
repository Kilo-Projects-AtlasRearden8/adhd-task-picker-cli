import unittest
import os
import tempfile
import picker


class TestEligible(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": 1, "title": "easy", "energy": "low", "minutes": 5, "done": False},
            {"id": 2, "title": "mid", "energy": "medium", "minutes": 20, "done": False},
            {"id": 3, "title": "hard", "energy": "high", "minutes": 60, "done": False},
            {"id": 4, "title": "finished", "energy": "low", "minutes": 5, "done": True},
        ]

    def test_low_energy_sees_only_low(self):
        c = picker.eligible(self.tasks, "low", 100)
        self.assertEqual([t["id"] for t in c], [1])

    def test_medium_energy_sees_low_and_medium(self):
        c = picker.eligible(self.tasks, "medium", 100)
        self.assertEqual(sorted(t["id"] for t in c), [1, 2])

    def test_high_energy_sees_all_undone(self):
        c = picker.eligible(self.tasks, "high", 100)
        self.assertEqual(sorted(t["id"] for t in c), [1, 2, 3])

    def test_minutes_filter(self):
        c = picker.eligible(self.tasks, "high", 10)
        self.assertEqual([t["id"] for t in c], [1])

    def test_done_tasks_excluded(self):
        c = picker.eligible(self.tasks, "high", 100)
        ids = [t["id"] for t in c]
        self.assertNotIn(4, ids)

    def test_next_choice_is_eligible(self):
        for _ in range(50):
            c = picker.eligible(self.tasks, "medium", 30)
            ids = {t["id"] for t in c}
            self.assertTrue(ids)
            self.assertLessEqual(ids, {1, 2})

    def test_empty_list_no_candidates(self):
        self.assertEqual(picker.eligible([], "high", 100), [])

    def test_next_id(self):
        self.assertEqual(picker.next_id([]), 1)
        self.assertEqual(picker.next_id(self.tasks), 5)

    def test_save_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "tasks.json")
            picker.save_tasks(path, self.tasks)
            loaded = picker.load_tasks(path)
            self.assertEqual(loaded, self.tasks)

    def test_load_missing_file(self):
        self.assertEqual(picker.load_tasks("/nonexistent/path.json"), [])
