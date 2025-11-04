from pico2d import *
import game_world
import game_framework
from boy import PIXEL_PER_METER


class Ball:
    image = None

    def __init__(self, x = 400, y = 300, velocity = 15):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y, self.velocity = x, y, velocity

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.x += self.velocity * game_framework.frame_time * PIXEL_PER_METER

        if self.x < 25 or self.x > 1600 - 25:
            game_world.remove_object(self)

