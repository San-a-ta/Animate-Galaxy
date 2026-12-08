
import turtle
import random
import math

# ---------------- SCREEN ----------------

screen = turtle.Screen()
screen.setup(1000, 750)
screen.bgcolor("#050817")
screen.title("Living Galaxy - Python Animation")
screen.tracer(0)

# Separate drawing pens
galaxy = turtle.Turtle()
galaxy.hideturtle()
galaxy.penup()
galaxy.speed(0)

background = turtle.Turtle()
background.hideturtle()
background.penup()
background.speed(0)

# ---------------- COLOURS ----------------

colors = [
    "#4169e1",
    "#6495ed",
    "#9370db",
    "#ba55d3",
    "#ff69b4",
    "#ff9acb",
    "#ffd166",
    "#fff3c4"
]

# ---------------- BACKGROUND STARS ----------------

stars = []

for _ in range(220):
    x = random.randint(-490, 490)
    y = random.randint(-360, 360)
    size = random.choice([1, 2, 2, 3])
    stars.append((x, y, size))

for x, y, size in stars:
    background.goto(x, y)
    background.dot(size, "white")

# ---------------- GALAXY PARTICLES ----------------

particles = []

for i in range(1100):

    arm = random.randint(0, 4)

    radius = random.uniform(12, 330)

    angle = (
        arm * 2 * math.pi / 5
        + radius * 0.025
        + random.uniform(-0.25, 0.25)
    )

    particles.append({
        "radius": radius,
        "angle": angle,
        "arm": arm,
        "speed": random.uniform(0.002, 0.009),
        "size": random.choice([1, 2, 2, 3]),
        "color": random.choice(colors)
    })

# ---------------- ANIMATION ----------------

rotation = 0
frame = 0

def animate():

    global rotation, frame

    galaxy.clear()

    rotation += 0.025
    frame += 1

    # Animate spiral particles
    for p in particles:

        r = p["radius"]

        angle = (
            p["angle"]
            + rotation
            + p["speed"] * frame
        )

        # Gentle breathing movement
        pulse = math.sin(frame * 0.025 + r * 0.03) * 2

        radius = r + pulse

        x = radius * math.cos(angle)
        y = radius * math.sin(angle) * 0.58

        galaxy.goto(x, y)

        if r < 65:
            color = random.choice(
                ["#ffd166", "#fff3c4", "#ffb347"]
            )
        else:
            color = p["color"]

        galaxy.dot(p["size"], color)

    # ---------------- GLOWING CORE ----------------

    pulse = 1 + 0.12 * math.sin(frame * 0.08)

    for radius in range(12, 0, -2):

        galaxy.goto(0, 0)

        size = int(radius * 2 * pulse)

        galaxy.dot(
            size,
            random.choice([
                "#ffb347",
                "#ffd166",
                "#fff3c4",
                "#ffffff"
            ])
        )

    # ---------------- TWINKLING STARS ----------------

    for _ in range(5):

        x = random.randint(-480, 480)
        y = random.randint(-350, 350)

        galaxy.goto(x, y)

        galaxy.dot(
            random.choice([1, 2, 3]),
            "#ffffff"
        )

    # Refresh screen
    screen.update()

    # Repeat animation
    screen.ontimer(animate, 40)


# ---------------- START ----------------

animate()

turtle.done()
