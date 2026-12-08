import unittest
from validate import validate


class EntryValidationTests(unittest.TestCase):
    def test_accepts_one_sentence_under_limit(self):
        self.assertEqual(validate("A single office joke."), [])

    def test_rejects_multiple_sentences(self):
        self.assertTrue(validate("First sentence. Second sentence."))

    def test_rejects_overlong_entry(self):
        self.assertTrue(validate("A" * 200 + "."))

    def test_rejects_missing_terminal_punctuation(self):
        self.assertTrue(validate("An unfinished joke"))


if __name__ == "__main__":
    unittest.main()
