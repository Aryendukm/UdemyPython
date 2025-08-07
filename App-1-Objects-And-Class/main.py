from random import randint
import turtle


class Point:

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def falls_in_rectangle(self, Rectangle):
    if Rectangle.point1.x < self.x < Rectangle.point2.x \
    and Rectangle.point1.y < self.y < Rectangle.point2.y:
      return print('True')
    else:
      return print('False')

class GuiPoint(Point):

  def draw(self,canvas):
    canvas.penup()
    canvas.goto(self.x, self.y)
    canvas.pendown()
    canvas.dot(10, 'red')


class Rectangle:

  def __init__(self, point1, point2):
    self.point1 = point1
    self.point2 = point2

  def area(self):
    return (self.point2.x - self.point1.x) * (self.point2.y - self.point1.y)


class GuiRectangle(Rectangle):

  def draw(self,canvas):
    # Go to certain coordinates
    canvas.penup()
    canvas.goto(self.point1.x,self.point1.y)
    canvas.pendown()

    for i in range(0,2):
      canvas.forward(self.point2.x - self.point1.x)
      canvas.left(90)
      canvas.forward(self.point2.y - self.point1.y)
      canvas.left(90)



gui_rectangle = GuiRectangle(Point(randint(0,100), randint(0,100)), Point(randint(200,400), randint(200,400)))
print('Rectangle cordinates: (', gui_rectangle.point1.x, ',', gui_rectangle.point1.y, ') and (', gui_rectangle.point2.x, ',', gui_rectangle.point2.y, ')')

user_point = GuiPoint(float(input("Guess x: ")), float(input("Guess y: ")))
user_point.falls_in_rectangle(gui_rectangle)

my_turtle = turtle.Turtle()
gui_rectangle.draw(my_turtle)
user_point.draw(my_turtle)

turtle.done()