from pico2d import *
import random
import game_framework

# 부엉이 나는 속도 30~50km/h 40km/h로 설정
# 부엉이 날개짓 평균 1~2초에 한번 1초 기준
# 부엉이 크기 평균 60~75cm 약 60cm로 설정
PIXEL_PER_METER = (1.0 / 0.03)  #1픽셀 3cm
FLY_SPEED_KMPH = 40.0
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            self.image = load_image('bird_animation.png')
        self.frame = 0
        self.x, self.y = random.randint(100, 700), random.randint(300, 550)

    def draw(self):
        self.image.draw(self.x, self.y)
        pass

    def update(self):
        self.x += FLY_SPEED_PPS * game_framework.frame_time #부엉이 이동 구현

        pass



