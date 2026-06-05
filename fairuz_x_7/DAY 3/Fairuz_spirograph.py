import turtle as turtle

tt = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor("black")

# curve as 20(relative)
tt.color('black')
tt.pensize(2)
tt.speed(10)

# Iterate six times in total
for i in range(6):
    
# Choose your color combination
 for color in ('red', 'magenta', 'blue',
              'cyan', 'green', 'white',
              'yellow'):
    tt.color(color)
    
    # Draw a circle of chosen size, 100 here
    tt.circle(100)
    
    # Move 10 pixels left to draw another circles
    tt.left(10)
    
# Hide the cursor(or turtle) which drew the circle
tt.hideturtle()