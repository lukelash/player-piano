"""Travel and force when pressing a key partway back from its front edge.

Treats the key as a rigid lever turning about a pivot. Lengths are in metres.
"""


def lever_ratio(pivot_distance_m: float, offset_m: float) -> float:
    """Travel at the press point divided by travel at the front edge.

    pivot_distance_m is measured from the front edge to the pivot, and offset_m
    from the front edge back to the press point.
    """
    if not 0 <= offset_m < pivot_distance_m:
        raise ValueError("press point must lie between front edge and pivot")
    return (pivot_distance_m - offset_m) / pivot_distance_m


def travel(front_travel_m: float, ratio: float) -> float:
    return front_travel_m * ratio


def press_force(
    front_travel_m: float,
    ratio: float,
    press_time_s: float,
    front_static_force_n: float,
    front_key_mass_kg: float,
    plunger_mass_kg: float,
) -> float:
    """Average force to press the key fully in press_time_s, from rest."""
    if press_time_s <= 0:
        raise ValueError("press_time_s must be positive")
    static_n = front_static_force_n / ratio
    mass_kg = front_key_mass_kg / ratio**2 + plunger_mass_kg
    acceleration = 2 * travel(front_travel_m, ratio) / press_time_s**2
    return static_n + mass_kg * acceleration


def main() -> None:
    inch = 0.0254
    print("Casio CTK-2500, pressed 1.75 in behind the front edge")
    for pivot_in in (5.4375, 6.4375):
        ratio = lever_ratio(pivot_in * inch, 1.75 * inch)
        force = press_force(0.0127, ratio, 0.025, 1.8, 0.030, 0.050)
        print(
            f"pivot {pivot_in:.2f} in: travel "
            f"{travel(0.0127, ratio) * 1000:.1f} mm, force {force:.1f} N"
        )


if __name__ == "__main__":
    main()
