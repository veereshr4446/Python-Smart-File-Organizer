import tempfile
import unittest
from pathlib import Path

from organizer import category_for, organize


class OrganizerTests(unittest.TestCase):
    def test_category(self):
        self.assertEqual(category_for(Path("a.JPG")), "Images")
        self.assertEqual(category_for(Path("a.xyz")), "Others")

    def test_dry_run_moves_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "a.png").write_text("x")
            organize(folder)
            self.assertTrue((folder / "a.png").exists())

    def test_apply_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "a.png").write_text("one")
            organize(folder, apply=True)
            (folder / "a.png").write_text("two")
            organize(folder, apply=True)
            self.assertEqual(sorted(p.name for p in (folder / "Images").iterdir()),
                             ["a (1).png", "a.png"])


if __name__ == "__main__":
    unittest.main()
