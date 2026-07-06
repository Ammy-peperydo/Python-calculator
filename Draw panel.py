import turtle

# Draw panel using Turtle graphics.
#
# Controls:
# - Arrow keys: move the pen up/down/left/right
# - u: lift the pen (do not draw while moving)
# - d: lower the pen (draw while moving)
# - r, g, b, e: change drawing color to red, green, blue, or erase
# - s, m, l: change pen size to small, medium, or large

screen = turtle.Screen()
screen.title("Drawing Panel")
screen.bgcolor("grey")

# A writer turtle displays the instructions at the top of the screen.
writer = turtle.Turtle()
writer.penup()
writer.goto(0, 300)
writer.color("dark grey")
writer.write(
    "Type 's' for small pen size, 'm' for medium, and 'l' for large. "
    "Press r/g/b to change color, u/d to lift/lower the pen, and e to erase.",
    align="center",
    font=("Arial", 14, "normal"),
)
writer.hideturtle()

# The drawing pen is a second turtle used for movement and drawing.
pen = turtle.Turtle()
pen.penup()
pen.speed(0)

# Movement functions move the current pen position by 10 pixels.
def up():
    pen.sety(pen.ycor() + 10)

def down():
    pen.sety(pen.ycor() - 10)

def left():
    pen.setx(pen.xcor() - 10)

def right():
    pen.setx(pen.xcor() + 10)

# Pen control functions lift or lower the pen.
def pen_up():
    pen.penup()

def pen_down():
    pen.pendown()

# Color functions change the drawing pen color.
def change_color_red():
    pen.color("red")

def change_color_green():
    pen.color("green")

def change_color_blue():
    pen.color("blue")

# Erase clears the drawing created by the pen. It does not remove the instruction text.
def erase():
    pen.clear()

# Pen size functions adjust the thickness of the drawing line.
def small_pen_size():
    pen.pensize(2)

def medium_pen_size():
    pen.pensize(4)

def large_pen_size():
    pen.pensize(6)

# Register keyboard event handlers.
screen.listen()
screen.onkeypress(up, "Up")
screen.onkeypress(down, "Down")
screen.onkeypress(left, "Left")
screen.onkeypress(right, "Right")
screen.onkeypress(pen_up, "u")
screen.onkeypress(pen_down, "d")
screen.onkeypress(change_color_blue, "b")
screen.onkeypress(change_color_green, "g")
screen.onkeypress(change_color_red, "r")
screen.onkeypress(erase, "e")
screen.onkeypress(small_pen_size, "s")
screen.onkeypress(medium_pen_size, "m")
screen.onkeypress(large_pen_size, "l")

turtle.done()