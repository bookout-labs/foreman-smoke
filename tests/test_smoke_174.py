import unittest
from pathlib import Path


class Smoke174Test(unittest.TestCase):
    def test_root_smoke_file_has_exact_contents(self):
        path = Path(__file__).resolve().parents[1] / "smoke_174.txt"
        self.assertTrue(
            path.is_file() and not path.is_symlink(),
            "smoke_174.txt must exist as a regular file in the repository root",
        )
        self.assertEqual(path.read_bytes(), b"smoke 174\n")


if __name__ == "__main__":
    unittest.main()
