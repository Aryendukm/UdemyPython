import numpy as np
from PIL import Image


class Canvas:

    def __init__(self, width, height, colour):
        self.width = width
        self.height = height
        self.colour = colour

        # Creating a 3D numpy array of zeros
        self.data = np.zeros((self.height, self.width, 3), dtype= np.uint8)
        # Change [0,0,0] with user given color
        self.data[:] = self.colour

    def make(self, imagepath):
        # Convert the current array into an image file
        img = Image.fromarray(self.data, 'RGB')
        img.save(imagepath)


class Square:

    def __init__(self, x, y, side, color):
        self.x = x
        self.y = y
        self.side = side
        self.color = color

    def draw(self, canvas):
        # Draws itself into the Canvas
        # Change a slice of the array with a new values
        canvas.data[self.x : self.x + self.side, self.y : self.y + self.side] = self.color


class Rectangle:

    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color

    def draw(self, canvas):
        canvas.data[self.x : self.x + self.width, self.y : self.y + self.height] = self.color


colors = {'white' : (255,255,255), 'red' : (255,0,0), 'green' : (0,255,0), 'blue' : (0,0,255)}
canva = Canvas(500, 100, colors['white'])
s1 = Square(0,0,50, colors['red'])
s1.draw(canva)
r1 = Rectangle(50,350, 50,150,colors['green'])
r1.draw(canva)
canva.make('img.jpg')