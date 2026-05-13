import pgzrun
from random import randint
score = 0
TITLE='clicktheanimalsgame'
WIDTH=500
HEIGHT = 500
flagM = 0
message = ""
horse = Actor('horse')
tiger = Actor('tiger')
panda = Actor('panda')
lion = Actor('lion')
monkey = Actor('monkey')
def draw():
    screen.clear()
    screen.fill(color = 'blue')
    horse.draw()
    tiger.draw()
    panda.draw()
    lion.draw()
    monkey.draw()
def randomXY():
    horse.x = randint(5, WIDTH-5)
    horse.y = randint(5, WIDTH-5)
    tiger.x = randint(5, WIDTH-5)
    tiger.y = randint(5, WIDTH-5)
    panda.x = randint(5, WIDTH-5)
    panda.y = randint(5, WIDTH-5)
    lion.x = randint(5, WIDTH-5)
    lion.y = randint(5, WIDTH-5)
    monkey.x = randint(5, WIDTH-5)
    monkey.y = randint(5, WIDTH-5)
def on_mouse_down (pos):
    global score
    global message
    if horse.collidepoint(pos):
        score = score+5

    if tiger.collidepoint(pos):
        score = score+4

    if panda.collidepoint(pos):
        score = score+3

    if lion.collidepoint(pos):
        score = score+2

    if monkey.collidepoint(pos):
        score = score+1
    message = score
    print(score)
randomXY()
pgzrun.go()
