"""Quick hand checks for the station. Run: python3 hand_checks.py
Units: N, mm, MPa. Same numbers as drawing FPS-008."""
from math import pi, sqrt

g = 9.81
person = 130 * g          # heaviest user, N
frame = 25.36 * g         # weight of the station, N
load = 2550               # twice body weight, N

# 1. Force on each foot
print(f"Each foot carries {(load + frame) / 4:.0f} N")

# 2. Sideways push that tips it: moments about the feet on one side
for name, hanging in (("full weight hanging", person), ("half weight", person / 2), ("empty", 0)):
    print(f"Tips at {(hanging + frame) * 945 / 2200:.0f} N with {name}")

# 3. Pull-up bar, treated as pinned where the hubs begin (cautious)
D, wall, span = 38.1, 2.413, 611
d = D - 2 * wall
I = pi / 64 * (D**4 - d**4)
M = load * span / 4
stress = M * (D / 2) / I
print(f"Bar stress {stress:.0f} MPa, safety factor {435 / stress:.2f}")

# 4. Leg lean, leg push and strap pull (floor friction ignored)
sideways = sqrt((945 - 330)**2 + (978.8 - 108.7)**2)   # hinge to foot, seen from above
height = 2095.6
R = (load + frame) / 4
print(f"Leg push {R * sqrt(1 + (sideways / height)**2):.0f} N, inward pull needed at the foot {R * sideways / height:.0f} N")

# 5. One 5 mm lock pin holding a whole leg by itself
force = 1467
area = pi / 4 * 5**2
print(f"Pin shear {force / area:.0f} MPa, tube wall squeeze {force / (5 * 2.79):.0f} MPa")
