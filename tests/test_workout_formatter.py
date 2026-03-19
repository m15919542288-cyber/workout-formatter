import unittest
from scripts.workout_formatter import format_workout

class TestWorkoutFormatter(unittest.TestCase):
    def test_format_20_floors(self):
        result = format_workout(20)
        self.assertIn("20 层", result)

    def test_format_low_floors_comment(self):
        # < 20 floors should contain "加油"
        result = format_workout(15)
        self.assertIn("加油", result)

    def test_format_high_floors_comment(self):
        # > 50 floors should contain "勋章"
        result = format_workout(60)
        self.assertIn("勋章", result)

    def test_format_medium_floors_comment(self):
        # 20 <= floors <= 50
        result = format_workout(30)
        self.assertIn("棒", result)

if __name__ == "__main__":
    unittest.main()
