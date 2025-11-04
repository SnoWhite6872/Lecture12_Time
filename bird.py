from pico2d import *


class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            self.image = load_image('bird100x100x14.png')

    def draw(self):
        pass

    def update(self):
        pass



