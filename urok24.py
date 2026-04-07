import pygame

pygame.init()

pygame.mixer.init()
win_sound = pygame.mixer.Sound('WIN.mp3')
pygame.mixer.music.load('phonovaya_musika.mp3')
pygame.mixer.music.set_volume(0.1)
pygame.mixer.music.play(-1)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, size, images):
        super().__init__()
        self.images = []
        for imagepas in images:
            image = pygame.image.load(imagepas)
            image = pygame.transform.scale(image, size)
            self.images.append(image)
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
    def update(self):
        self.index = (self.index + 1) % len(self.images)
        self.image = self.images[self.index]
    def move(self, keys):
        if keys[pygame.K_UP]:
            self.rect.y = self.rect.y - 3
        if keys[pygame.K_DOWN]:
            self.rect.y = self.rect.y + 3
        if keys[pygame.K_LEFT]:
            self.rect.x = self.rect.x - 3
        if keys[pygame.K_RIGHT]:
            self.rect.x = self.rect.x + 3
        if keys[pygame.K_SPACE]:
            self.rect.y = 10
            self.rect.x = 100
class Obstacle(pygame.sprite.Sprite):
    def __init__(self, x, y, a, b, red, green, blue):
        super().__init__()
        self.image = pygame.Surface((a, b))
        self.image.fill((red, green, blue))
        self.rect = self.image.get_rect(topleft = (x, y))
class Items(pygame.sprite.Sprite):
    def __init__(self, x, y , h, w):
        super().__init__()
        self.image = pygame.Surface((h, w))
        self.rect = self.image.get_rect(topleft = (x, y))






screen = pygame.display.set_mode((800, 640))
pygame.display.set_caption('sprite move')

# путь к картинке
player_images = ['sprites/sprite1.png', 'sprites/sprite2.png', 'sprites/sprite3.png', 'sprites/sprite4.png', 'sprites/sprite5.png', 'sprites/sprite6.png', 'sprites/sprite7.png', 'sprites/sprite8.png', 'sprites/sprite9.png', 'sprites/sprite10.png', 'sprites/sprite11.png']

player = Player(30, 30, (70,70), player_images)
sprites = ['sprites/player_walk1.png', 'sprites/player_walk2.png',]
player2 = Player(670, 470, (80, 80), sprites)

items_sprite =['sprites/key.png']
key = Items(100, 100, 200, 200)

obstacle1 = Obstacle(x = 650, y = 0, a = 30, b = 315, red = 255, green= 0, blue = 0)
obstacle2 = Obstacle(x = 480, y = 120, a = 30, b = 200, red = 0, green = 255, blue = 0)
obstacle3 = Obstacle(x = 480, y = 310, a = 400, b = 30, red = 0, green = 0, blue = 255)
obstacle4 = Obstacle(x = 300, y = 120, a = 30, b = 350 ,red = 255, green = 255, blue = 255)
obstacle5 = Obstacle(x = 300, y = 450, a = 300, b = 30, red = 255, green = 0, blue = 255)
obs6 = Obstacle(x = 120, y = 120, a = 30, b = 480, red  = 0, green = 255, blue = 255)
obs7 = Obstacle(x = 120, y = 600, a = 480, b = 30, red = 100, green = 255, blue = 100)
obs8 = Obstacle(x = 600, y = 450, a = 30, b = 180, red = 100, green = 150, blue = 200)



all_sprites = pygame.sprite.Group() # создали группу спрайтов
all_sprites.add(player)# добавили объект player в группу спрайто all_sprites
all_sprites.add(player2)
all_sprites.add(key)
all_sprites.add(obstacle1)
all_sprites.add(obstacle2)
all_sprites.add(obstacle3)
all_sprites.add(obstacle4)
all_sprites.add(obstacle5, obs6, obs7, obs8)





clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pressed = pygame.key.get_pressed()
    player.move(pressed)
    #player2.move(pressed)
    if pygame.sprite.spritecollide(player, [obstacle1, obstacle2, obstacle3, obstacle4, obstacle5, obs6, obs7, obs8], False):
        print("вы проиграли. Игра завершена")
        running = False
    if pygame.sprite.spritecollide(player, [player2], False):
        print('вы выбрались из лабиритна')
        win_sound.play()


    screen.fill((0,0,0))

    all_sprites.update()
    all_sprites.draw(screen)


    pygame.display.update()
    clock.tick(100)
pygame.quit()

