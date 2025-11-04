from pico2d import *
import random
import game_framework

# 부엉이 나는 속도 30~50km/h 40km/h로 설정
# 부엉이 날개짓 평균 1~2초에 한번 1초 기준
# 부엉이 크기 몸길이 평균 60~75cm 약 60cm로 설정 1픽셀당 3cm 60cm -> 20픽셀 가로 몸길이 60cm 세로 몸 길이 30cm
PIXEL_PER_METER = (1.0 / 0.03)  #1픽셀 3cm
FLY_SPEED_KMPH = 40.0
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

TIME_PER_ACTION = 1 # 부엉이 날개짓 1초에 한번
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14
FRAMES_PER_SECOND = FRAMES_PER_ACTION / ACTION_PER_TIME


class Bird:
    image = None

    def __init__(self):
        if Bird.image == None:
            self.image = load_image('bird_animation.png')
        self.frame = 0
        self.x, self.y = random.randint(100, 1500), random.randint(300, 550)
        self.dir = 1 #부엉이 이동 방향

    def draw(self):
        if self.dir == 1:
            if self.frame < 5:
                self.image.clip_draw(int(self.frame)*183, 168 *2, 183, 168, self.x, self.y, 20, 10)
            elif self.frame > 9:
                self.image.clip_draw((int(self.frame) -10) * 183, 0, 183, 168, self.x, self.y, 20, 10)
            else:
                self.image.clip_draw((int(self.frame)-5) * 183, 168, 183, 168, self.x, self.y, 20, 10)
        elif self.dir == -1:
            if self.frame <5:
                self.image.clip_composite_draw(int(self.frame)*183, 168 *2, 183, 168, 0, 'h', self.x, self.y, 20, 10)
            elif self.frame > 9:
                self.image.clip_composite_draw((int(self.frame)-10) * 183, 0 * 2, 183, 168, 0, 'h', self.x, self.y, 20, 10)
            else:
                self.image.clip_composite_draw((int(self.frame) - 5) * 183, 168 * 1, 183, 168, 0, 'h', self.x, self.y, 20, 10)


    def update(self):
        self.x += self.dir*FLY_SPEED_PPS * game_framework.frame_time #부엉이 이동 구현
        self.frame = (self.frame + FRAMES_PER_SECOND * game_framework.frame_time) % 14 #부엉이 날개짓 프레임
        if self.x < 10:
            self.dir = 1
        elif self.x > 1590:
            self.dir = -1




