import unittest
from pathlib import Path


class Smoke217Test(unittest.TestCase):
    def test_root_fixture_is_regular_file_with_exact_bytes(self):
        fixture = Path(__file__).resolve().parents[1] / "smoke_217.txt"
        self.assertFalse(fixture.is_symlink(), "smoke_217.txt must not be a symlink")
        self.assertTrue(fixture.exists(), "smoke_217.txt is absent from the repository root")
        self.assertTrue(fixture.is_file(), "smoke_217.txt must be a regular file")
        self.assertEqual(fixture.read_bytes(), b"smoke 217\n")


if __name__ == "__main__":
    unittest.main()
