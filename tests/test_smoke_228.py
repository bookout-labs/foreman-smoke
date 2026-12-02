import unittest
from pathlib import Path


class Smoke228Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_228.txt"
        self.assertTrue(
            not fixture.is_symlink() and fixture.is_file(),
            "smoke_228.txt must be a regular file at the repository root",
        )
        self.assertEqual(fixture.read_bytes(), b"smoke 228\n")


if __name__ == "__main__":
    unittest.main()
