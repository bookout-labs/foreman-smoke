import unittest
from pathlib import Path


class Smoke284Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_284.txt"
        self.assertTrue(
            not fixture.is_symlink() and fixture.is_file(),
            "smoke_284.txt is missing or is not a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 284\n")


if __name__ == "__main__":
    unittest.main()
