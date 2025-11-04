from pico2d import *
import random

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            self.image = load_image('bird100x100x14.png')

        self.x, self.y = random.randint(100, 700), random.randint(300, 550)

    def draw(self):
        pass

    def update(self):
        pass



