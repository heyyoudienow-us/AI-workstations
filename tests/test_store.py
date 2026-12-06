from pathlib import Path
import tempfile
import unittest

from app.store import Store


class StoreTests(unittest.TestCase):
    def test_tasks_and_state_persist(self):
        with tempfile.TemporaryDirectory() as directory:
            db_path = Path(directory) / "test.db"
            store = Store(db_path)
            task_id = store.add_task("Build desktop shell")
            store.set_state("Paused")
            reopened = Store(db_path)
            self.assertGreater(task_id, 0)
            self.assertEqual(reopened.get_state(), "Paused")
            self.assertEqual(reopened.list_tasks()[0]["title"], "Build desktop shell")


if __name__ == "__main__":
    unittest.main()
