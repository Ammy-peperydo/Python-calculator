import turtle
import time
import random

# Simple Snake Game using Turtle graphics.
# The snake moves continuously and grows when it eats food.
# The game ends when the snake hits the wall or its own body.
#
# Controls:
# - w / Up: move up
# - s / Down: move down
# - a / Left: move left
# - d / Right: move right

# Game settings
WIDTH = 600
HEIGHT = 600
DELAY = 0.1

score = 0
high_score = 0

# Set up the screen
wn = turtle.Screen()
wn.title("Simple Snake Game")
wn.bgcolor("black")
wn.setup(width=WIDTH, height=HEIGHT)
wn.tracer(0)  # Turn off automatic screen updates

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

segments = []

# Score display
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, HEIGHT // 2 - 40)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))

# Functions
# Movement functions update the snake head direction without allowing a direct reverse.

def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    x = head.xcor()
    y = head.ycor()

    if head.direction == "up":
        head.sety(y + 20)
    if head.direction == "down":
        head.sety(y - 20)
    if head.direction == "left":
        head.setx(x - 20)
    if head.direction == "right":
        head.setx(x + 20)


# Keyboard bindings
# Both WASD and arrow keys move the snake.
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# Main game loop
# This loop updates the screen, checks collisions, moves the snake,
# and resets the game when the snake dies.
while True:
    wn.update()

    # Check for border collision
    if (
        head.xcor() > WIDTH / 2 - 10
        or head.xcor() < -WIDTH / 2 + 10
        or head.ycor() > HEIGHT / 2 - 10
        or head.ycor() < -HEIGHT / 2 + 10
    ):
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"

        # Hide the segments
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()

        score = 0
        DELAY = 0.1
        pen.clear()
        pen.write(
            f"Score: {score}  High Score: {high_score}",
            align="center",
            font=("Courier", 24, "normal"),
        )

    # Check for collision with food
    if head.distance(food) < 20:
        # Move food to a random location
        x = random.randint(-WIDTH // 2 + 20, WIDTH // 2 - 20)
        y = random.randint(-HEIGHT // 2 + 20, HEIGHT // 2 - 20)
        food.goto(x - (x % 20), y - (y % 20))

        # Add a new segment to the snake body
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("light green")
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        DELAY = max(0.05, DELAY - 0.005)

        pen.clear()
        pen.write(
            f"Score: {score}  High Score: {high_score}",
            align="center",
            font=("Courier", 24, "normal"),
        )

    # Move the end segments first in reverse order
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Check for collision with snake body
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"
            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()
            score = 0
            DELAY = 0.1
            pen.clear()
            pen.write(
                f"Score: {score}  High Score: {high_score}",
                align="center",
                font=("Courier", 24, "normal"),
            )

    time.sleep(DELAY)

wn.mainloop()
