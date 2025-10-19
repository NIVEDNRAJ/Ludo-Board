import turtle

t=turtle.Turtle()
t.pensize(2)

t.speed(0)
t.penup()
t.goto(225,225)
t.pendown()
t.right(90)

#boundary
for i in range(4):
    t.forward(450)
    t.right(90)

#square
def square(c,x,y):
    t.fillcolor(c)
    t.begin_fill()
    t.penup()
    t.goto(x,y)
    t.pendown()
    for i in range(4):
        t.forward(180)
        t.left(90)
    t.end_fill()

square("blue",45,225)
    
    
t.fillcolor("yellow")
t.begin_fill()
t.penup()
t.goto(45,-225)
t.pendown()
for i in range(4):
    t.left(90)
    t.forward(180)
t.end_fill()


###left square
t.fillcolor("red")
t.begin_fill()
t.penup()
t.goto(-225,45)
t.pendown()
t.left(90)
for i in range(4):
    t.forward(180)
    t.left(90)
t.end_fill()


#bottom left square
t.fillcolor("green")
t.begin_fill()
t.penup()
t.goto(-225,-45)
t.pendown()
for i in range(4):
    t.forward(180)
    t.right(90)
t.end_fill()

    


#center square
t.penup()
t.goto(45,45)
t.pendown()
for i in range(4):
    t.right(90)
    t.forward(90)

    
##triangles in center square
def triangle(c,angle,x,y):
    t.fillcolor(c)
    t.begin_fill()
    t.right(angle)
    t.goto(0,0)
    t.goto(x,y)
    t.end_fill()
def triangle1(c,angle,x,y):
    t.fillcolor(c)
    t.begin_fill()
    t.left(angle)
    t.goto(0,0)
    t.goto(x,y)
    t.end_fill()

triangle("blue",120,-45,45)
triangle1("red",90,-45,-45)
triangle("green",90,45,-45)
triangle("yellow",90,45,45)

t.left(30)


def grid():
    t.forward(150)
    t.right(90)
    t.forward(60)
    t.right(90)
    t.forward(30)
    t.right(90)
    t.forward(30)
    t.left(90)
    t.forward(120)

def grid_color(x,y,color,x1,y1,x2,y2,x3,y3):
    t.penup()
    t.goto(x,y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    grid()
    t.end_fill()
    t.goto(x1,y1)
    t.goto(x2,y2)
    t.goto(x3,y3)
    

#grid right horizontal colored
t.penup()
t.goto(45,-15)
t.pendown()
t.right(180)
t.goto(225,-15)
t.goto(225,15)
t.goto(45,15)
t.fillcolor("yellow")
t.begin_fill()
grid()
t.end_fill()


def grid_black(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()
    for _ in range(3):   
        t.forward(30)
        t.left(90)
        t.forward(90)
        t.right(90)
        t.forward(30)
        t.right(90)
        t.forward(90)
        t.left(90)
    
#grid right
grid_black(225,45)
t.penup()
t.goto(195,-15)
t.pendown()
t.goto(165,-15)


#grid left horizontal color
grid_color(-45,-15,"red",-225,15,-225,-15,-45,-15)

t.right(180)

##grid left
grid_black(-45,45)

t.left(90)

#grid bottom verti color
grid_color(15,-45,"green",-15,-225,15,-225,15,-45)

#grid bottom
grid_black(45,-225)


#grid top verti color
grid_color(-15,45,"blue",15,225,-15,225,-15,45)


###grid top
grid_black(-45,225)


 #white square left top
t.penup()
t.goto(-195,195)
t.pendown()
t.fillcolor("white")
t.begin_fill()
for _ in range(4):
    t.forward(120)
    t.left(90)
t.end_fill()

 #white square right top
t.penup()
t.goto(75,195)
t.pendown()
t.fillcolor("white")
t.begin_fill()
for _ in range(4):
    t.forward(120)
    t.left(90)
t.end_fill()

 #white square left bottom
t.penup()
t.goto(-195,-75)
t.pendown()
t.fillcolor("white")
t.begin_fill()
for _ in range(4):
    t.forward(120)
    t.left(90)
t.end_fill()

 #white square right bottom
t.penup()
t.goto(75,-75)
t.pendown()
t.fillcolor("white")
t.begin_fill()
for _ in range(4):
    t.forward(120)
    t.left(90)
t.end_fill()

##small circles

def circle_rg():
    t.fillcolor("red")
    t.begin_fill()
    t.circle(10)
    t.penup()
    t.forward(60)
    t.pendown()
    t.circle(10)
    t.end_fill()
    t.penup()
    t.forward(210)
    t.pendown()
    t.fillcolor("green")
    t.begin_fill()
    t.circle(10)
    t.penup()
    t.forward(60)
    t.pendown()
    t.circle(10)
    t.end_fill()

def circle_by():
    t.fillcolor("blue")
    t.begin_fill()
    t.circle(10)
    t.penup()
    t.forward(60)
    t.pendown()
    t.circle(10)
    t.end_fill()
    t.penup()
    t.forward(210)
    t.pendown()
    t.fillcolor("yellow")
    t.begin_fill()
    t.circle(10)
    t.penup()
    t.forward(60)
    t.pendown()
    t.circle(10)
    t.end_fill()

    
def circle_positioning(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()


circle_positioning(-175,165)
circle_rg()
circle_positioning(-115,165)
circle_rg()
circle_positioning(95,165)
circle_by()
circle_positioning(155,165)
circle_by()
t.hideturtle()
turtle.done()
