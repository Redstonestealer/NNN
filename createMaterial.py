import nn
from data import *
pygame.init()
screen = pygame.display.set_mode((512, 512))
points = []
brush = 30

running = True
mouseDown = False
clock = pygame.time.Clock()

data=[]

number = 0
def promptNumber():
    global number
    number = random.randint(0, 9)
    print("Draw a "+str(number))
promptNumber()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouseDown = True
        elif event.type == pygame.MOUSEBUTTONUP:
            mouseDown = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                data.append(Data(screen, number))

                screen.fill((0, 0, 0))
                promptNumber()
    if mouseDown: pygame.draw.circle(screen, (255, 255, 255), pygame.mouse.get_pos(), brush)
    pygame.display.update()
    clock.tick(45)
pygame.quit()
print("Saving")
finalData = []
for d in data:
    finalData+=d.save()
with open('data.bin', 'ab') as file:
    file.write(bytes(finalData))