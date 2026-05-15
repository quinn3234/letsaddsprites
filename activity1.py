import pygame, random 

pygame.init()

SC,BC = pygame.USEREVENT+1, pygame.USEREVENT+2

BG = [pygame.Color(c) for c in ['blue','lightblue','darkblue']]
SP = [pygame.Color(c) for c in ['yellow','magenta','orange', 'white']]

class Sprite(pygame.sprite.Sprite):
    def __init__(s,c,h,w):
        super().__init__()
        s.image = pygame.Surface((w,h))
        s.image.fill(c)
        s.rect = s.image.get_rect(x=random.randint(0,480), y=random.randint(0,370))
        s.v = [random.choice([-1.1]), random.choice([-1,1])]

    def update(s):
        s.rect.move_ip(s.v)
        if s.rect.left<=0 or s.rect.right>=500:
           s.v[0]*=-1
           pygame.event.post(pygame.event.Event(SC))
           pygame.event.post(pygame.event.Event(BC))

        if s.rect.top<0 or s.rect.bottom>=400:
            s.v[1]*=-1
            pygame.event.post(pygame.event.Event(SC))
            pygame.event.post(pygame.event.Event(BC))

    def change(s):
        s.image.fill(random.choice(SP))

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")

bg = random.choice(BG)
sp = Sprite(random.choice(SP),20,30)

grp = pygame.sprite.Group(sp)

clock = pygame.time.Clock()
run = True

while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        elif e.type == SC:
            sp.change()
        elif e.type == BC:
            bg = random.choice(BG)

    grp.update()
    screen.fill(bg)
    grp.draw(screen)

    pygame.display.flip()
    clock.tick(240)

pygame.quit()          