import random
import turtle

# setup window
turtle.setup(800, 800)
turtle.setworldcoordinates(-2.5, 0, 2.5, 10)  # zoom so fern is visible
turtle.bgcolor("black")
turtle.hideturtle()
turtle.speed(0)  # fastest
turtle.tracer(0, 0)  # manual screen updates

# starting point
x, y = 0, 0

# draw the fern
for i in range(50000):  # reduce for speed
    # draw a green pixel
    turtle.penup()
    turtle.goto(x, y)
    turtle.dot(2, "green")

    # random transformation
    r = random.random()
    if r < 0.01:
        x, y = (0, 0.16 * y)
    elif r < 0.86:
        x, y = (0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6)
    elif r < 0.93:
        x, y = (0.20 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6)
    else:
        x, y = (-0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44)

    # update screen every 1000 points
    if i % 1000 == 0:
        turtle.update()

turtle.update()
turtle.done()


