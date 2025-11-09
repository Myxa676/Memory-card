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

player = Player('hero.png', 5, height - 80, 4)
monster = Enemy('cyborg.png', width - 80, 280, 2)
final = GameSprite('treasure.png', width - 120, height - 80, 0)

while game:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            game = False
    
    window.blit(background, (0, 0))
    player.update()
    monster.update()
    
    player.reset()
    monster.reset()
    final.reset()

    pygame.display.update()
    clock.tick(FPS)