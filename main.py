import turtle
import random

ti = turtle.Turtle()
screen = turtle.Screen()
screen.colormode(255)
pensize = 1

def move_fd():
    ti.fd(10)

def move_bd():
    ti.bk(10)

def turn_right():
    ti.right(10)

def turn_left():
    ti.left(10)

def change_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    ti.color(r,g,b)

def big_line():
    global pensize
    pensize += 1
    ti.pensize(pensize)

def small_line():
    global pensize
    pensize -= 1
    ti.pensize(pensize)

def pen_up():
    ti.penup()

def pen_down():
    ti.pendown()

def clear():
    ti.clear()

screen.listen()
screen.onkey(move_fd, "Up")
screen.onkey(move_bd, "Down")
screen.onkey(turn_right, "Right")
screen.onkey(turn_left, "Left")
screen.onkey(change_color, "c")
screen.onkey(big_line, "b")
screen.onkey(small_line, "s")
screen.onkey(pen_up, "u")
screen.onkey(pen_down, "d")
screen.onkey(clear, "q")

screen.exitonclick()