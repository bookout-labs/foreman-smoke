import unittest
from pathlib import Path


class Smoke197Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_197.txt"
        self.assertTrue(
            fixture.is_file() and not fixture.is_symlink(),
            "smoke_197.txt must be a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 197\n")


if __name__ == "__main__":
    unittest.main()
