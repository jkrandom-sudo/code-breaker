import unittest

import code_breaker as core


class FixedRng:
    def sample(self, seq, length):
        return list(seq[:length])

    def choice(self, seq):
        return seq[-1]


class TestCore(unittest.TestCase):
    def test_config_falls_back_to_normal(self):
        self.assertEqual(core.config("missing"), core.config("normal"))

    def test_make_secret_unique(self):
        self.assertEqual(core.make_secret("easy", FixedRng()), "012")

    def test_make_secret_allows_repeats_on_hard(self):
        self.assertEqual(core.make_secret("hard", FixedRng()), "99999")

    def test_validate_guess(self):
        self.assertTrue(core.validate_guess("123", "easy"))
        self.assertTrue(core.validate_guess("99999", "hard"))
        self.assertFalse(core.validate_guess("112", "easy"))
        self.assertFalse(core.validate_guess("12", "easy"))
        self.assertFalse(core.validate_guess("abc", "easy"))

    def test_feedback_unique_digits(self):
        self.assertEqual(core.feedback("1234", "1243"), (2, 2))
        self.assertEqual(core.feedback("1234", "5678"), (0, 0))

    def test_feedback_duplicate_digits(self):
        self.assertEqual(core.feedback("1122", "2211"), (0, 4))
        self.assertEqual(core.feedback("1112", "2111"), (2, 2))

    def test_is_solved(self):
        self.assertTrue(core.is_solved("123", "123"))
        self.assertFalse(core.is_solved("123", "321"))

    def test_hint_and_mask(self):
        revealed = set()
        self.assertEqual(core.masked_secret("123", revealed), "???")
        self.assertEqual(core.hint("123", revealed), (0, "1"))
        self.assertEqual(core.masked_secret("123", revealed), "1??")
        self.assertEqual(core.hint("123", revealed), (1, "2"))
        self.assertEqual(core.hint("123", revealed), (2, "3"))
        self.assertIsNone(core.hint("123", revealed))

    def test_score_for(self):
        self.assertEqual(core.score_for("easy", 2, 1), 55)
        self.assertEqual(core.score_for("normal", 2, 1), 110)
        self.assertEqual(core.score_for("hard", 0, 10), 3)
        self.assertEqual(core.score_for("easy", 2, 1, solved=False), 0)


if __name__ == "__main__":
    unittest.main()
