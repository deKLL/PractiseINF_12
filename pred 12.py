import tkinter

class Kruh:
    def __init__(self, r, x, y):
        self.r, self.x, self.y = r, x, y
        self.farba = "blue"

def kresli(kruh):
    r, x, y = kruh.r, kruh.x, kruh.y
    canvas.create_oval(x-r, y-r, x+r, y+r, fill=kruh.farba)

canvas = tkinter.Canvas()
canvas.pack()

a = Kruh(70, 200, 100)
kresli(a)
