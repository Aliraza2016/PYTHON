# part 1 - IMPORT AND SCREEN SETUP
import turtle

paper = turtle.Screen()
paper.bgcolor("black")
paper.title("neon Mandala")

# part 2 - CREATE THE TURTLE PEN
pen = turtle.Turtle()
pen.speed("fastest") # skip the slow animation so it draws instantly
pen.hideturtle()

# PART 3 - OUTER COLOR SPIRAL (MOVMENT + LOOPS + COLOR)
colors = ["red","orange","yellow","lime","cyan","violet","pink","white"]

for i in range(80):
    pen.color(colors[i % len(colors)]) ## cycles through thr color list endlessly
    pen.width(2)
    pen.forward(i * 2)
    pen.right(91) # turns it 91 degrees -- 1 degree extra creates the spiral drift

# KEEP WINDOW OPEN
turtle.done()