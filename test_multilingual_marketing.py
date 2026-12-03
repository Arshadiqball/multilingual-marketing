import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import multilingual_marketing as m
class LanguageTests(unittest.TestCase):
    def test_the_longer_term_wins(self):
        result = m.adapt("Book airport parking", {"parking": "estacionamiento", "airport parking": "aparcamiento"}, "es-ES")
        self.assertEqual(result["text"], "Book aparcamiento")

    def test_unknown_words_stay(self):
        result = m.adapt("Book today", {"parking": "aparcamiento"}, "es-ES")
        self.assertEqual(result["text"], "Book today")

    def test_an_empty_glossary_is_rejected(self):
        with self.assertRaises(ValueError):
            m.adapt("Book", {}, "es-ES")
