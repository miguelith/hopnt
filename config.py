import os

import pygame

# Screen Settings
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 360
FPS = 60

# Assets Location
ASSETS = os.path.join(os.path.dirname(__file__), "assets")

# Game UI
UI_DIR = os.path.join(ASSETS, "ui")
MENU_FILENAME = "menu.png"
GAME_OVER_FILENAME = "game_over.png"
GAME_SCOREBOARD_FILENAME = "scoreboard.png"
GAME_JUMP_KEY_FILENAME = "jump_key.png"
BASE_BG_COLOR = "#fd7c72"
JUMP_KEY_TEXT_LOC = pygame.Vector2(320, 340)
SCORE_TEXT_LOC = pygame.Vector2(320, 32)

FONT_SIZE = 24
CREDITS_FONT_SIZE = 12
FONT_COLOR = "black"
CREDITS_FONT_COLOR = "white"
CREDITS_POS = pygame.Vector2(16, 316)

# Game SFX
AUDIO_DIR = os.path.join(ASSETS, "audio")
JUMP_AUDIO_FILENAME = "jump.ogg"
BGM_AUDIO_FILENAME = "bgm.ogg"

# Game State
DIFFICULTY_INCREASE_RATE = 0.01

# Parallax
PARALLAX_DIR = os.path.join(ASSETS, "bg")
PARALLAX_LAYER_3_FILENAME = "parallax_3.png"
PARALLAX_LAYER_2_FILENAME = "parallax_2.png"
PARALLAX_LAYER_1_FILENAME = "parallax_1.png"
PLATFORM_FILENAME = "platform.png"
PARALLAX_LAYER_3_POS = pygame.Vector2(0, 76)
PARALLAX_LAYER_2_POS = pygame.Vector2(0, 152)
PARALLAX_LAYER_1_POS = pygame.Vector2(0, 178)
PLATFORM_POSITION = pygame.Vector2(0, 270)
INITIAL_PARALLAX_LAYER_1_SPEED = 120
INITIAL_PARALLAX_LAYER_2_SPEED = 60
INITIAL_PARALLAX_LAYER_3_SPEED = 20
INITIAL_PLATFORM_SPEED = 200

# Player
PLAYER_DIR = os.path.join(ASSETS, "player")
PLAYER_RUN_PATTERN = "run_*.png"
PLAYER_JUMP_PATTERN = "jump_*.png"
PLAYER_FRAME_DURATION = 0.1

# Obstacles
OBSTACLE_DIR = os.path.join(ASSETS, "obstacles")
OBSTACLE_ROCK_FILENAME = "rock.png"
OBSTACLE_LOG_FILENAME = "log.png"
OBSTACLE_MUSHROOM_FILENAME = "mushroom.png"
OBSTACLE_MIN_INTERVAL = 0.8
OBSTACLE_MAX_INTERVAL = 1.6
OBSTACLE_SPAWN_LOC_X = 672
INITIAL_OBSTACLE_SPEED = 200

# Physics
PLAYER_JUMP_STRENGTH = 480
GRAVITY = 1600

# Jump Key Swap Mechanics
JUMP_KEYS = [
    pygame.K_1,
    pygame.K_2,
    pygame.K_3,
    pygame.K_4,
    pygame.K_5,
    pygame.K_6,
    pygame.K_7,
    pygame.K_8,
    pygame.K_9,
    pygame.K_0,
    pygame.K_q,
    pygame.K_w,
    pygame.K_e,
    pygame.K_r,
    pygame.K_t,
    pygame.K_y,
    pygame.K_u,
    pygame.K_i,
    pygame.K_o,
    pygame.K_p,
    pygame.K_a,
    pygame.K_s,
    pygame.K_d,
    pygame.K_f,
    pygame.K_g,
    pygame.K_h,
    pygame.K_j,
    pygame.K_k,
    pygame.K_l,
    pygame.K_z,
    pygame.K_x,
    pygame.K_c,
    pygame.K_v,
    pygame.K_b,
    pygame.K_n,
    pygame.K_m,
]
