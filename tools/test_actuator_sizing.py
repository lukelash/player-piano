import unittest

from actuator_sizing import KeyModel


class KeyModelTest(unittest.TestCase):
    def test_hand_calculated_case(self):
        model = KeyModel(
            hammer_mass_kg=0.01,
            speed_ratio=5.0,
            action_mass_kg=0.10,
            actuator_mass_kg=0.05,
            static_force_n=0.5,
            travel_m=0.01,
        )
        # Mass 0.4 kg, key speed 1 m/s, acceleration 50 m/s^2.
        self.assertAlmostEqual(model.effective_mass_kg, 0.4)
        self.assertAlmostEqual(model.average_force(5.0), 20.5)
        self.assertAlmostEqual(model.travel_time(5.0), 0.02)

    def test_dynamic_force_scales_with_speed_squared(self):
        model = KeyModel(static_force_n=0.0)
        self.assertAlmostEqual(
            model.average_force(4.0), 4 * model.average_force(2.0)
        )

    def test_work_matches_kinetic_energy(self):
        model = KeyModel(static_force_n=0.0)
        work = model.average_force(3.0) * model.travel_m
        energy = 0.5 * model.effective_mass_kg * model.key_speed(3.0) ** 2
        self.assertAlmostEqual(work, energy)

    def test_rejects_invalid_values(self):
        with self.assertRaises(ValueError):
            KeyModel(travel_m=0)
        with self.assertRaises(ValueError):
            KeyModel().average_force(0)


if __name__ == "__main__":
    unittest.main()
