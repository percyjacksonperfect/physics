import math
name = input("What's your name future physics wizard? ")
name = name.strip()
name = name.capitalize ()
print(f"hello, {name}, this a a calculator for the horizontal displacement of simple projectile motion with no net change in height")
v = float(input("initial velocity: "))
g = 9.81
theta = float(input("angle (degrees): "))
sin_theta = math.sin(2*(math.radians(theta)))
displacement = ((v ** 2) * sin_theta)/g
print("horizontal displacement:", displacement)
