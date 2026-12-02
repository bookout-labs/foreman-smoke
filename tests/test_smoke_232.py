import stat
import unittest
from pathlib import Path


class Smoke232Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_232.txt"
        self.assertTrue(
            stat.S_ISREG(fixture.lstat().st_mode),
            "smoke_232.txt must be a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 232\n")


if __name__ == "__main__":
    unittest.main()
