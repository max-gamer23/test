def pv2(c, d = 5):
    print("The first number is: ", c)
    print("The last number is: ", d)
    while d > c:
        print(c)
        c = c + 1
import turtle
t = turtle.Turtle()
def draw_square(w):
    for i in range(4):
        t.forward(w)
        t.right(90)
def draw_triangle(s):
    for i in range(3):
        t.forward(s)
        t.right(120)
def draw_circle(r = 5):
    print("The area is: ", (r / 2) * (r / 2) * π)
    for i in range(360):
        t.forward(r * π / 360)
        t.right(1)
def draw(shape, size):
    for i in range(shape):
        t.forward(size)
        t.right(360 / shape)
import math
π = math.pi
draw_circle(100)