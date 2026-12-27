import unittest

from press_point import lever_ratio, press_force, travel


class PressPointTest(unittest.TestCase):
    def test_travel_shrinks_toward_pivot(self):
        self.assertAlmostEqual(lever_ratio(0.2, 0.0), 1.0)
        self.assertAlmostEqual(lever_ratio(0.2, 0.05), 0.75)
        self.assertAlmostEqual(travel(0.012, 0.75), 0.009)

    def test_hand_calculated_force(self):
        # Ratio 0.5: static 4 N, mass 0.1/0.25 + 0.1 = 0.5 kg,
        # travel 5 mm in 50 ms gives 4 m/s^2, so 4 + 2 = 6 N.
        self.assertAlmostEqual(press_force(0.01, 0.5, 0.05, 2.0, 0.1, 0.1), 6.0)

    def test_slow_press_approaches_static_force(self):
        self.assertAlmostEqual(
            press_force(0.01, 0.5, 100.0, 2.0, 0.1, 0.1), 4.0, places=5
        )

    def test_rejects_invalid_values(self):
        with self.assertRaises(ValueError):
            lever_ratio(0.1, 0.1)
        with self.assertRaises(ValueError):
            press_force(0.01, 0.5, 0, 2.0, 0.1, 0.1)


if __name__ == "__main__":
    unittest.main()
