import unittest
from pathlib import Path


class Smoke211Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_211.txt"
        self.assertTrue(fixture.exists(), "smoke_211.txt is missing from the repository root")
        self.assertTrue(
            not fixture.is_symlink() and fixture.is_file(),
            "smoke_211.txt must be a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 211\n")


if __name__ == "__main__":
    unittest.main()
