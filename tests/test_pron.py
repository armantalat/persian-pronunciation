import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import pron  # noqa: E402


class TestPron(unittest.TestCase):
    def test_norm_arabic_variants(self):
        self.assertEqual(pron.norm("كُتابيّة"), "کتابیه")

    def test_matches_with_suffix(self):
        hits = pron.matches("گل‌های سرخ و خوش")
        words = {e["word"] for e in hits}
        self.assertIn("گل", words)
        self.assertIn("خوش", words)

    def test_validate_ok(self):
        data = {
            "engine": "suno",
            "lines": [
                {
                    "n": 1,
                    "original": "یل و گرز",
                    "roman": "yal-o gorz",
                    "model": "یَل و گُرز",
                    "flag": False,
                    "note": "",
                    "respelled": False,
                }
            ],
        }
        self.assertEqual(pron.validate(data), [])

    def test_validate_rejects_silent_word_change(self):
        data = {
            "engine": "suno",
            "lines": [
                {
                    "n": 1,
                    "original": "نان تازه",
                    "roman": "nān-e tāze",
                    "model": "نونِ تازه",
                    "flag": False,
                    "note": "",
                    "respelled": False,
                }
            ],
        }
        errs = pron.validate(data)
        self.assertTrue(any("changes the words" in e for e in errs))

    def test_validate_requires_note_for_homograph(self):
        data = {
            "engine": "suno",
            "lines": [
                {
                    "n": 1,
                    "original": "مهر تو",
                    "roman": "mehr-e to",
                    "model": "مِهرِ تو",
                    "flag": False,
                    "note": "",
                    "respelled": False,
                }
            ],
        }
        errs = pron.validate(data)
        self.assertTrue(any("homograph" in e for e in errs))

    def test_lexicon_has_utf8_bom(self):
        raw = (ROOT / "references" / "lexicon.csv").read_bytes()
        self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))


if __name__ == "__main__":
    unittest.main()
