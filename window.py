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
PLAYER_X = 100
PLAYER_Y = 100

GRAVITY = 0.5
FRICTION = 0.4
PLAYER_VELOCITY_X = 5
PLAYER_VELOCITY_Y = -10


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
floor_tile_image = load_img("floor-tile.png", (TILE_SIZE, TILE_SIZE))
pygame.init()

# setting window, clock
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("My first game - pygame")
pygame.display.set_icon(player_image_right)
clock = pygame.time.Clock()


# Defining player game
class Player(pygame.Rect):
  def __init__(self):
    pygame.Rect.__init__(self, PLAYER_X, PLAYER_Y, PLAYER_WIDTH, PLAYER_HEIGHT)
    self.image = player_image_right
    self.velocity_x = 0
    self.velocity_y = 0
    self.jumping = False
    self.direction = 'right'

  def update_image(self):
    if self.jumping:
      if self.direction == 'right':
        self.image = player_image_jump_right
      elif self.direction == 'left':
        self.image = player_image_jump_left
    else:
      if self.direction == 'right':
        self.image = player_image_right
      elif self.direction == 'left':
        self.image = player_image_left

class Tile(pygame.Rect):
  def __init__(self, x, y, image):
    pygame.Rect.__init__(self, x, y, TILE_SIZE, TILE_SIZE)
    self.image = image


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


def check_tile_collision():
  # for tile in tiles:
  #   if player.collidedict(tile):
  #     return tile
  # return None
  idx = player.collidelist(tiles)
  if idx != -1:
      return tiles[idx]
  return None


def check_tile_collision_x():
  tile = check_tile_collision()
  if tile is not None:
    if player.velocity_x < 0:
      player.left = tile.right
    elif player.velocity_x > 0:
      player.right = tile.left
    player.velocity_x = 0


def check_tile_collision_y():
  tile = check_tile_collision()
  if tile is not None:
    if player.velocity_y < 0:
      player.top = tile.bottom
    elif player.velocity_y > 0:
      player.bottom = tile.top
      player.jumping = False
    player.velocity_y = 0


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
  check_tile_collision_x()

  # vertical movement
  player.velocity_y += GRAVITY
  player.y += player.velocity_y
  check_tile_collision_y()


def draw():
  window.fill((20, 18, 167))
  window.blit(background_image, (0, 0))
  player.update_image()
  window.blit(player.image, player)

  for tile in tiles:
    window.blit(tile.image, tile)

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

# GAME start here
player = Player()

tiles = []
create_map()

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      exit()

  handle_movements()
  move()
  draw()
  pygame.display.update()
  clock.tick(60)
