"""First-order estimate of the force needed to play a piano key.

Assumes constant net force from rest until the hammer is released, and rigid
coupling between key and hammer. Real actions flex, so treat results as sizing
guidance and replace the default masses with measurements when available.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class KeyModel:
    """Key and action properties, all referred to the point being pressed."""

    hammer_mass_kg: float = 0.011
    speed_ratio: float = 5.5  # hammer speed / key speed
    action_mass_kg: float = 0.100  # key and action, excluding the hammer
    actuator_mass_kg: float = 0.050
    static_force_n: float = 0.6  # weight and friction resisting the press
    travel_m: float = 0.009  # travel until the hammer is released

    def __post_init__(self):
        if self.speed_ratio <= 0 or self.travel_m <= 0:
            raise ValueError("speed_ratio and travel_m must be positive")

    @property
    def effective_mass_kg(self) -> float:
        reflected_hammer = self.hammer_mass_kg * self.speed_ratio**2
        return reflected_hammer + self.action_mass_kg + self.actuator_mass_kg

    def key_speed(self, hammer_speed_m_s: float) -> float:
        if hammer_speed_m_s <= 0:
            raise ValueError("hammer speed must be positive")
        return hammer_speed_m_s / self.speed_ratio

    def average_force(self, hammer_speed_m_s: float) -> float:
        """Average actuator force in newtons."""
        speed = self.key_speed(hammer_speed_m_s)
        acceleration = speed**2 / (2 * self.travel_m)
        return self.effective_mass_kg * acceleration + self.static_force_n

    def travel_time(self, hammer_speed_m_s: float) -> float:
        """Seconds from the start of motion until the hammer is released."""
        return 2 * self.travel_m / self.key_speed(hammer_speed_m_s)


def main() -> None:
    model = KeyModel()
    print("| Hammer speed (m/s) | Average force (N) | Travel time (ms) |")
    print("| --- | --- | --- |")
    for speed in (0.7, 1.25, 2.0, 4.0, 6.8):
        force = model.average_force(speed)
        time_ms = model.travel_time(speed) * 1000
        print(f"| {speed:.2f} | {force:.1f} | {time_ms:.0f} |")


if __name__ == "__main__":
    main()
