import pgzrun
import random

WIDTH = 500
HEIGHT = 500
TITLE = "Bee and the flower"

score = 0
game_over = False

bee = Actor("bee")
bee.pos = 300, 300

flower = Actor("flower")
flower.pos = 200,200


def draw():
    global score
    screen.blit("bg", (0,0))
    screen.draw.text("Score = " + str(score), color = "red", topright = (500, 50))
    bee.draw()
    flower.draw()
    if game_over:
        screen.fill("black")
        screen.draw.text("GAME OVER", color = "white", center = (250, 250))
        screen.draw.text("Your final score is: " + str(score), color = "white", center = (250, 180))

def update():
    global score
    if keyboard.left:
        bee.x -= 2
    if keyboard.right:
        bee.x += 2
    if keyboard.up:
        bee.y -= 2
    if keyboard.down:
        bee.y += 2
    flower_c = bee.colliderect(flower)

    if flower_c:
        flower.x = random.randint(50, 450)
        flower.y = random.randint(50, 450)
        score = score + 1

def timer():
    global game_over
    game_over = True

clock.schedule(timer, 60.0)

pgzrun.go()