import unittest
from main import letter_combinations

class TestLetterCombinations(unittest.TestCase):
    def test_two_digits(self):
        self.assertEqual(
            letter_combinations("23"),
            ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        )

    def test_empty_input(self):
        self.assertEqual(letter_combinations(""), [])

    def test_one_digit(self):
        self.assertEqual(
            letter_combinations("2"),["a", "b", "c"])

    def test_four_digits(self):
        result = letter_combinations("2345")
        self.assertEqual(len(result), 81)

    def test_maximum_combinations(self):
        result = letter_combinations("7777")
        self.assertEqual(len(result), 256)

    def test_more_than_four_digits(self):
        with self.assertRaises(ValueError):
            letter_combinations("23456")

    def test_invalid_digit_one(self):
        with self.assertRaises(ValueError):
            letter_combinations("1")

    def test_invalid_digit_zero(self):
        with self.assertRaises(ValueError):
            letter_combinations("0")

    def test_invalid_character_letter(self):
        with self.assertRaises(ValueError):
            letter_combinations("a")

    def test_invalid_special_character(self):
        with self.assertRaises(ValueError):
            letter_combinations("*")

if __name__ == '__main__':
    unittest.main()
