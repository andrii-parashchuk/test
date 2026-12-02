import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from app import get_angles, get_rectangle_angles


class TestShapesUnittest(unittest.TestCase):
    def test_triangle_angles(self):
        self.assertEqual(get_angles(3), [60, 60, 60])

    def test_square_angles(self):
        self.assertEqual(get_angles(4), [90, 90, 90, 90])

    def test_rectangle_angles(self):
        self.assertEqual(get_rectangle_angles(), [90, 90, 90, 90])

    def test_invalid_sides(self):
        with self.assertRaises(ValueError):
            get_angles(5)


if __name__ == "__main__":
    unittest.main()