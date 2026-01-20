import pygame
from sys import exit
import os

# Game variables
TILE_SIZE = 32
GAME_WIDTH = 512
GAME_HEIGHT = 512
PLAYER_DISTANCE = 5

PLAYER_WIDTH = 42
PLAYER_HEIGHT = 48
PLAYER_JUMP_WIDTH = 52
PLAYER_JUMP_HEIGHT = 60
PLAYER_SHOOT_WIDTH = 62 # Same height as PLAYER_HEIGHT
PLAYER_JUMP_SHOOT_WIDTH = 58 # same height as PLAYER_JUMP_HEIGHT

PLAYER_X = 100
PLAYER_Y = 100

GRAVITY = 0.5
FRICTION = 0.4
PLAYER_VELOCITY_X = 5
PLAYER_VELOCITY_Y = -10
HEALTH_WIDTH = 16
HEALTH_HEIGHT = 4


PLAYER_BULLET_WIDTH = 16
PLAYER_BULLET_HEIGHT = 12
PLAYER_BULLET_VELOCITY_X = 8

# enemy variables
METALL_WIDTH = 36
METALL_HEIGHT = 30




def load_img(image_name, scale=None):
  image = pygame.image.load(os.path.join("images", image_name))
  if scale is not None:
    image = pygame.transform.scale(image, scale)
  return image

# images
background_image = load_img("background.png")
player_image_right = load_img("megaman-right.png", (PLAYER_WIDTH, PLAYER_HEIGHT))
player_image_left = load_img("megaman-left.png", (PLAYER_WIDTH, PLAYER_HEIGHT))
player_image_jump_right = load_img("megaman-right-jump.png", (PLAYER_JUMP_WIDTH, PLAYER_JUMP_HEIGHT))
player_image_jump_left = load_img("megaman-left-jump.png", (PLAYER_JUMP_WIDTH, PLAYER_JUMP_HEIGHT))
player_image_shoot_right = load_img("megaman-right-shoot.png", (PLAYER_SHOOT_WIDTH, PLAYER_HEIGHT))
player_image_shoot_left = load_img("megaman-left-shoot.png", (PLAYER_SHOOT_WIDTH, PLAYER_HEIGHT))
player_image_jump_shoot_right = load_img("megaman-right-jump-shoot.png", (PLAYER_JUMP_SHOOT_WIDTH, PLAYER_JUMP_HEIGHT))
player_image_jump_shoot_left = load_img("megaman-left-jump-shoot.png", (PLAYER_JUMP_SHOOT_WIDTH, PLAYER_JUMP_HEIGHT))
player_image_bullet = load_img("bullet.png", (PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT))

floor_tile_image = load_img("floor-tile.png", (TILE_SIZE, TILE_SIZE))
metall_left_image = load_img("metall-left.png", (METALL_WIDTH, METALL_HEIGHT))
health_image = load_img("health.png", (HEALTH_WIDTH, HEALTH_HEIGHT))


pygame.init()

# setting window, clock
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("My first game - pygame")
pygame.display.set_icon(player_image_right)
clock = pygame.time.Clock()

# custom event
INVINCIBLE_END = pygame.USEREVENT + 0
SHOOTING_END = pygame.USEREVENT + 1


# Defining player game
class Player(pygame.Rect):
  class Bullet(pygame.Rect):
    def __init__(self):
      if player.direction == 'left':
        pygame.Rect.__init__(self, player.x, player.y + TILE_SIZE/2, PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT)
        self.velocity_x = -PLAYER_BULLET_VELOCITY_X
      elif player.direction == 'right':
        pygame.Rect.__init__(self, player.right, player.y + TILE_SIZE/2, PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT)
        self.velocity_x = PLAYER_BULLET_VELOCITY_X
      self.image = player_image_bullet

  def __init__(self):
    pygame.Rect.__init__(self, PLAYER_X, PLAYER_Y, PLAYER_WIDTH, PLAYER_HEIGHT)
    self.image = player_image_right
    self.velocity_x = 0
    self.velocity_y = 0
    self.jumping = False
    self.direction = 'right'
    self.invincible = False
    self.max_health = 28
    self.health = self.max_health
    self.shooting = False
    self.bullets = []

  def update_image(self):
    if self.jumping and self.shooting:
      if self.direction == 'right':
        self.image = player_image_jump_shoot_right
      elif self.direction == 'left':
        self.image = player_image_jump_shoot_left
    elif self.shooting:
      if self.direction == 'right':
        self.image = player_image_shoot_right
      elif self.direction == 'left':
        self.image = player_image_shoot_left
    elif self.jumping:
      if self.direction == 'right':
        self.image = player_image_jump_right
      elif self.direction == 'left':
        self.image = player_image_jump_left
    else:
      if self.direction == 'right':
        self.image = player_image_right
      elif self.direction == 'left':
        self.image = player_image_left

  def set_invincible(self, milliseconds = 1000):
    self.invincible = True
    pygame.time.set_timer(INVINCIBLE_END, milliseconds, 1) # event_called, milliseconda, repetitions

  def set_shooting(self):
    self.shooting = True
    self.bullets.append(Player.Bullet())


class Tile(pygame.Rect):
  def __init__(self, x, y, image):
    pygame.Rect.__init__(self, x, y, TILE_SIZE, TILE_SIZE)
    self.image = image


class Metall(pygame.Rect):
  def __init__(self, x, y):
    pygame.Rect.__init__(self, x, y, METALL_WIDTH, METALL_HEIGHT)
    self.image = metall_left_image
    self.velocity_y = 0
    self.direction = 'left'
    self.jumping = False



def create_map():
  for i in range(17):
    tile = Tile( i*TILE_SIZE, 14* TILE_SIZE, floor_tile_image )
    tiles.append(tile)

  for i in range(4):
    tile2 = Tile(TILE_SIZE*6 + i* TILE_SIZE, 11* TILE_SIZE, floor_tile_image)
    tiles.append(tile2)

  for i in range(2):
    tile3 = Tile(TILE_SIZE*2, 13* TILE_SIZE - i* TILE_SIZE, floor_tile_image )
    tiles.append(tile3)
  tile4 = Tile(TILE_SIZE*3, 13*TILE_SIZE , floor_tile_image)
  tiles.append(tile4)

  for i in range(3):
    metall = Metall(TILE_SIZE*(9+i * 1.5), TILE_SIZE* 6)
    metalls.append(metall)


def check_tile_collision(character):
  idx = character.collidelist(tiles)
  if idx != -1:
      return tiles[idx]
  return None


def check_tile_collision_x(character):
  tile = check_tile_collision(character)
  if tile is not None:
    if character.velocity_x < 0:
      character.left = tile.right
    elif character.velocity_x > 0:
      character.right = tile.left
    character.velocity_x = 0


def check_tile_collision_y(character):
  tile = check_tile_collision(character)
  if tile is not None:
    if character.velocity_y < 0:
      character.top = tile.bottom
    elif character.velocity_y > 0:
      character.bottom = tile.top
      character.jumping = False
    character.velocity_y = 0


def move():
  # applies friction in opposite direction of the movement
  if player.direction == "left" and player.velocity_x < 0:
    player.velocity_x += FRICTION
  elif player.direction == "right" and player.velocity_x > 0:
    player.velocity_x -= FRICTION
  else:
    player.velocity_x = 0
  player.x += player.velocity_x

  # horizontal movement (stop player from leaving boundry)
  if player.x < 0:
    player.x = 0
  elif player.x + player.width > GAME_WIDTH:
    player.x = GAME_WIDTH - player.width
  check_tile_collision_x(player)

  # vertical movement
  player.velocity_y += GRAVITY
  player.y += player.velocity_y
  check_tile_collision_y(player)

  # bullet movement
  for bullet in player.bullets:
    bullet.x += bullet.velocity_x

  # metall movement
  for metall in metalls:
    metall.velocity_y += GRAVITY
    metall.y += metall.velocity_y
    check_tile_collision_y(metall)

    if not player.invincible and player.colliderect(metall):
      print("Collision with metall")
      player.health -= 1
      player.set_invincible()



def draw():
  window.fill((20, 18, 167))
  window.blit(background_image, (0, 0))

  player.update_image()
  window.blit(player.image, player)

  # draws metall
  for metall in metalls:
    window.blit(metall.image, metall)

  # draws tiles
  for tile in tiles:
    window.blit(tile.image, tile)

  # draws player bullets
  for bullet in player.bullets:
    window.blit(bullet.image, bullet)

  # draws health
  pygame.draw.rect(window, 'black', (TILE_SIZE, TILE_SIZE, HEALTH_WIDTH, HEALTH_HEIGHT* player.max_health))
  for i in range(player.max_health - player.health, player.max_health):
    window.blit(health_image, (TILE_SIZE, TILE_SIZE + i* HEALTH_HEIGHT, HEALTH_WIDTH, HEALTH_HEIGHT))

  # draws Blue bars to indicate game border
  pygame.draw.rect(window, (20, 18, 167), (0, 512, 1080, 50))
  pygame.draw.rect(window, (20, 18, 167), (512, 0, 200, 512))


def handle_movements():
  keys = pygame.key.get_pressed()
  if (keys[pygame.K_UP] or keys[pygame.K_w]) and not player.jumping:
    player.velocity_y = PLAYER_VELOCITY_Y
    player.jumping = True

  if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    player.velocity_x = PLAYER_VELOCITY_X
    player.direction = "right"

  if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    player.velocity_x = -PLAYER_VELOCITY_X
    player.direction = "left"

  if keys[pygame.K_x] or keys[pygame.K_SPACE]:
    player.set_shooting()

# GAME start here
player = Player()
metalls = []
tiles = []
create_map()

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      exit()

    if event.type == INVINCIBLE_END:
      player.invincible = False

  handle_movements()
  move()
  draw()
  pygame.display.update()
  clock.tick(60)
