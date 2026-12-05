import pygame as pg
import random
import math

FPS = 150
WIDTH, HEIGHT = 600, 500
MINT = (230, 254, 212)
ORANGE = (255, 150, 100)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# до начала игрового цикла отображаем объекты:
r = 30
x = random.randint(0, WIDTH - r)
y = random.randint(0, HEIGHT - r)
pg.draw.circle(screen, ORANGE, (x, y), r)  # рисуем круг
pg.display.update()  # обновляем окно

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
        elif event.type == pg.MOUSEBUTTONDOWN and event.button in (4, 5):
            dist = ((x - event.pos[0]) ** 2 + (y - event.pos[1]) ** 2) ** 0.5
            if dist <= r:
                if event.button == 4:
                    r+=6
                    if r >= 200:
                        r = 200
                elif event.button == 5:
                    r-=6
                    if r <= 30:
                        r = 30

    if not flag_play:
        break

    if x > WIDTH - r:
        x = WIDTH - r
    if y > HEIGHT - r:
        y = HEIGHT - r
    if x < 0 + r:
        x = 0 + r
    if y < 0 + r:
        y = 0 + r

     # изменение состояний объектов:
    keys = pg.mouse.get_pressed()
    x1, y1 = pg.mouse.get_pos()
    if keys[1]:

        distance = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if distance <= r:
            x = random.randint(r, WIDTH - r)
            y = random.randint(r, HEIGHT - r)
            r = 30

    if keys[0]:
        distance = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if distance <= r:
            r+=1
        if r>= 200:
            r = 200


    if keys[2]:
        distance = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if distance <= r:
            r-=1
        if r <= 30:
            r = 30
            distance = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)



    screen.fill(MINT)  # заливаем фон, стирая предыдущий круг
    pg.draw.circle(screen, ORANGE, (x, y), r)  # рисуем новый, сдвинутый круг

    pg.display.update()  # обновляем окно
