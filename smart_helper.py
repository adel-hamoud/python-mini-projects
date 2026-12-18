import math


def quadratic_roots(a, b, c):
    """Solve ax^2 + bx + c = 0 and return real or complex roots."""
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero for a quadratic equation.")
    discriminant = b**2 - 4 * a * c
    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return ("real_distinct", root1, root2)
    if discriminant == 0:
        root = -b / (2 * a)
        return ("real_repeated", root)
    real_part = -b / (2 * a)
    imag_part = math.sqrt(-discriminant) / (2 * a)
    return ("complex", complex(real_part, imag_part), complex(real_part, -imag_part))


def free_fall_distance(time_sec, gravity=9.81):
    """Calculate free-fall distance in meters: d = 0.5 * g * t^2."""
    if time_sec < 0:
        raise ValueError("Time cannot be negative.")
    return 0.5 * gravity * (time_sec**2)


def kinetic_energy(mass_kg, velocity_ms):
    """Calculate kinetic energy in Joules: KE = 0.5 * m * v^2."""
    if mass_kg < 0:
        raise ValueError("Mass cannot be negative.")
    return 0.5 * mass_kg * (velocity_ms**2)


def main():
    print("=== Smart Math & Physics Helper ===")
    print("Quadratic (1, -5, 6):", quadratic_roots(1, -5, 6))
    print("Quadratic (1, 2, 5):", quadratic_roots(1, 2, 5))
    print(f"Free fall (t=3s): {free_fall_distance(3):.2f} m")
    print(f"Kinetic energy (m=2kg, v=5m/s): {kinetic_energy(2, 5):.2f} J")


if __name__ == "__main__":
    main()
