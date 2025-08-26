import pygame as p
import time
p.init()
gamedisplay = p.display.set_mode((1000, 700))
p.display.set_caption("game")
r = 0
g = 0
b = 0
pen_color = (0,0,0)
gamedisplay.fill((255, 255, 255))
def choose(color):
    global pen_color
    p.draw.rect(gamedisplay, (120, 120, 120), (0, 0, 70, 700))
    p.draw.rect(gamedisplay, (0, 0, 0), (3, 10, 25, 25))
    p.draw.rect(gamedisplay, (255, 0, 0), (31, 10, 25, 25))
    p.draw.rect(gamedisplay, (0, 255, 0), (3, 38, 25, 25))
    p.draw.rect(gamedisplay, (0, 0, 255), (31, 38, 25, 25))
    p.draw.rect(gamedisplay, (255, 255, 0), (3, 66, 25, 25))
    p.draw.rect(gamedisplay, (255, 0, 255), (31, 66, 25, 25))
    p.draw.rect(gamedisplay, (0, 255, 255), (3, 94, 25, 25))
    p.draw.rect(gamedisplay, (255, 140, 0), (31, 94, 25, 25))
    if color == 0:
        p.draw.rect(gamedisplay, (255,255,255), (10, 18, 8, 8))
        pen_color = (0,0,0)
    if color == 1:
        p.draw.rect(gamedisplay, (0,0,0), (40, 18, 8, 8))
        pen_color=(255, 0, 0)
    if color == 2:
        p.draw.rect(gamedisplay, (0,0,0), (10, 48, 8, 8))
        pen_color= (0,255,0)
    if color == 3:
        p.draw.rect(gamedisplay, (0,0,0), (40, 48, 8, 8))
        pen_color = (0,0,255)
    if color == 4:
        p.draw.rect(gamedisplay, (0,0,0), (10, 74, 8, 8))
        pen_color = (255, 255, 0)
    if color == 5:
        p.draw.rect(gamedisplay, (0,0,0), (40, 74, 8, 8))
        pen_color = (255, 0, 255)
    if color == 6:
        p.draw.rect(gamedisplay, (0,0,0), (10, 102, 8, 8))
        pen_color= (0,255,255)
    if color == 7:
        p.draw.rect(gamedisplay, (0,0,0), (40, 102, 8, 8))
        pen_color= (255,140,0)

    
choose(0)
while True:
    for event in p.event.get():
        if event.type == p.QUIT:
            exit()
        if p.mouse.get_pressed()[0]:
            
            pos = p.mouse.get_pos()
            if pos[0] > 75:
                p.draw.circle(gamedisplay, pen_color, (pos[0], pos[1]), 8,)
            elif 3<pos[0]<28 and 10<pos[1]<35:
                choose(0)
            elif 31<pos[0]<56 and 10<pos[1]<35:
                choose(1)
            elif 3<pos[0]<28 and 38<pos[1]<38+25:
                choose(2)
            elif 31<pos[0]<56 and 38<pos[1]<38+25:
                choose(3)
            elif 3<pos[0]<28 and 66<pos[1]<66+25:
                choose(4)
            elif 31 < pos[0]<56 and 66 <pos[1]<66+25:
                choose(5)
            elif 3< pos[0]<28 and 94 <pos[1]<94+25:
                choose(6)
            elif 31< pos[0]<56 and 94 <pos[1]<94+25:
                choose(7)
            
    
    
    p.display.update()
