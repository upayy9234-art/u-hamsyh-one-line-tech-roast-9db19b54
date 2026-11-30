"""Local gate tests for the One-Line Tech Roast entry."""

import os
import tempfile
import unittest
from pathlib import Path

import main


class RoastGateTest(unittest.TestCase):
    def test_line_passes_gate(self) -> None:
        text = main.entry_text()
        self.assertTrue(1 <= len(text) <= 160)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        text.encode("utf-8")

    def test_writes_entry_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("MAKEFUN_OUTPUT_DIR")
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
            finally:
                if old is None:
                    os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
                else:
                    os.environ["MAKEFUN_OUTPUT_DIR"] = old
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.strip(), main.entry_text())

    def test_deterministic(self) -> None:
        self.assertEqual(main.entry_text(), main.entry_text())


if __name__ == "__main__":
    unittest.main()
