import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bd_phone import parse, normalize, is_valid, extract_all  # noqa: E402


class BDPhoneTests(unittest.TestCase):
    def test_formats(self):
        for raw in ["01712345678", "1712345678", "8801712345678", "+880 1712-345678", "00880 1712 345 678", "(+88) 01712345678", 8801712345678]:
            self.assertEqual(normalize(raw), "+8801712345678", raw)
        self.assertEqual(normalize("+8801912345678", "national"), "01912345678")
        self.assertEqual(normalize("01912345678", "international"), "8801912345678")

    def test_invalid(self):
        for raw in ["01212345678", "0171234567", "017123456789", "", None, "+1 555 010 2000"]:
            self.assertFalse(is_valid(raw), raw)

    def test_operator_and_mask(self):
        self.assertEqual(parse("01812345678").operator, "Robi")
        self.assertEqual(parse("01312345678").operator, "Grameenphone")
        self.assertEqual(parse("01512345678").masked, "01512****78")

    def test_extract(self):
        text = "Call 01712-345678 or +8801812345678; old: 01712345678, fake 0121234567"
        self.assertEqual([p.national for p in extract_all(text)], ["01712345678", "01812345678"])


if __name__ == "__main__":
    unittest.main()
