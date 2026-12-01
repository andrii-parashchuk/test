import unittest
from unittest.mock import patch

from app import Figure, count_vowels, read_positive_int, validate_positive_number


class TestLab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.default_length = 5

    @classmethod
    def tearDownClass(cls):
        cls.default_length = None

    def setUp(self):
        self.square = Figure("квадрат", self.default_length)

    def tearDown(self):
        del self.square

    def test_validate_positive_number_ok(self):
        self.assertEqual(10, validate_positive_number(10))

    def test_validate_positive_number_error(self):
        with self.assertRaises(ValueError):
            validate_positive_number(-3)

    def test_count_vowels(self):
        self.assertEqual(2, count_vowels("hello"))
        self.assertEqual(0, count_vowels(""))
        self.assertEqual(0, count_vowels("12345 !@#"))
        self.assertEqual(4, count_vowels("Україна"))

    def test_figure_getters(self):
        self.assertEqual("квадрат", self.square.get_figure_type())
        self.assertEqual(5, self.square.get_figure_length())

    def test_figure_angles_subtest(self):
        cases = [
            ("трикутник", 3),
            ("квадрат", 4),
            ("прямокутник", 4),
        ]
        for fig_type, expected_angles in cases:
            with self.subTest(fig_type=fig_type):
                fig = Figure(fig_type, 4)
                self.assertEqual(expected_angles, fig.get_angles())

    def test_figure_invalid_cases(self):
        with self.assertRaises(ValueError):
            Figure("квадрат", 0)
        with self.assertRaises(ValueError):
            Figure("квадрат", -2)
        with self.assertRaises(ValueError):
            Figure("коло", 5)

    @patch("builtins.input", return_value="7")
    def test_read_positive_int_ok(self, mock_input):
        self.assertEqual(7, read_positive_int())
        mock_input.assert_called_once()

    @patch("builtins.input", return_value="-1")
    def test_read_positive_int_error(self, mock_input):
        with self.assertRaises(ValueError):
            read_positive_int()
        mock_input.assert_called_once()


if __name__ == "__main__":
    unittest.main()