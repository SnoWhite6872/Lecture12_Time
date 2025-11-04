from pico2d import *
import random

# 부엉이 나는 속도 3~50km/h
# 부엉이 날개짓 평균 1~2초에 한번 1초 기준
PIXEL_PER_METER = (1.0 / 0.03)  #1픽셀 3cm


class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            self.image = load_image('bird_animation.png')

        self.x, self.y = random.randint(100, 700), random.randint(300, 550)

    def draw(self):
        self.image.draw(self.x, self.y)
        pass

    def update(self):
        pass



