import pygame
import random
class Data:
    data=[]
    def __init__(self, screen: pygame.Surface, value):
        self.data=[]
        self.value=value
        for y in range(16):
            for x in range(16):
                parts=0
                for dx in range(32):
                    for dy in range(32):
                        if (screen.get_at((x*32+dx,y*32+dy))==(255, 255, 255)):
                            parts+=1
                self.data.append(min(int(parts/4), 255))

    def saveAsImage(self):
        number = random.randint(0,1000)
        surface = pygame.Surface((16,16))
        for i in range(len(self.data)):
            d = int(self.data[i])
            surface.set_at((i%16, i//16), (d,d,d))
        pygame.image.save(surface, str (number)+"data.png")
    def save(self):
        return [self.value]+self.data