import tempfile
import unittest
from pathlib import Path
import son_of_anton


class TestSonOfAnton(unittest.TestCase):
    def test_detects_dinesh_artifact(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "bad.py"
            f.write_text("x = 1  # TODO: fix later\n")
            issues = son_of_anton.audit_file(f)
            self.assertEqual(len(issues), 1)


if __name__ == "__main__":
    unittest.main()
