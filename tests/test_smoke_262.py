import unittest
from pathlib import Path


class Smoke262Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_262.txt"
        self.assertTrue(
            not fixture.is_symlink() and fixture.is_file(),
            "smoke_262.txt is missing or is not a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 262\n")


if __name__ == "__main__":
    unittest.main()
