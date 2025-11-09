#создай игру "Лабиринт"!
import pygame


width = 700
height = 500

window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Лабиринт")

background = pygame.transform.scale(pygame.image.load("background.jpg"), (width, height))


game = True
clock = pygame.time.Clock()
FPS = 60

pygame.mixer.init()
pygame.mixer.music.load("jungles.ogg")
pygame.mixer.music.play()


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        self.image = pygame.transform.scale(pygame.image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < width - 80:
            self.rect.x += self.speed

        if keys[pygame.K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.x < height - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
   direction = "left"
   def update(self):
        if self.rect.x <= 470:
            self.direction = "right"
        if self.rect.x >= width - 85:
            self.direction = "left"

        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed



class Wall(pygame.sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y , wall_width, wall_height):
        super().__init__()
        self.color1 = color_1
        self.color2 = color_2
        self.color3 = color_3
        self.width =  wall_width
        self.height = wall_height
        self.image =  pygame.Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


player = Player('hero.png', 5, height - 80, 4)
monster = Enemy('cyborg.png', width - 80, 280, 2)
final = GameSprite('treasure.png', width - 120, height - 80, 0)

w1 = Wall(154, 205, 50, 100, 20, 450, 10)
w2 = Wall(154, 205, 50, 100, 400, 350, 10)
w3 = Wall(154, 205, 50, 100, 20, 10, 300)
w4 = Wall(154, 165, 90, 170, 150, 320, 10) 
w5 = Wall(154, 185, 80, 170, 25, 10, 350)

pygame.font.init()
font = pygame.font.Font(None, 70)
win = font.render("You Win", True, (255, 215, 0))
lose = font.render("You Lose", True, (180, 215, 0))

money = pygame.mixer.Sound('money.ogg')
kick = pygame.mixer.Sound('kick.ogg')

finish = False


while game:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False
    
    if not finish:
        window.blit(background, (0, 0))
        player.update()
        monster.update()

        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()
        w4.draw_wall()
        w5.draw_wall()

        player.reset()
        monster.reset()
        final.reset()

        if pygame.sprite.collide_rect(player, final):
            finish = True
            window.blit(win, (200, 200))
            money.play()

        if pygame.sprite.collide_rect(player, monster) or pygame.sprite.collide_rect(player, w1) or pygame.sprite.collide_rect(player, w2) or pygame.sprite.collide_rect(player, w3):
            finish = True 
            window.blit(lose, (200, 200))
            kick.play()

    pygame.display.update() 
    clock.tick(FPS)
