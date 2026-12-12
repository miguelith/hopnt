import os
import random
from enum import Enum

import pygame

from config import (
    FONT_COLOR,
    FONT_SIZE,
    GAME_SCOREBOARD_FILENAME,
    INITIAL_OBSTACLE_SPEED,
    INITIAL_PARALLAX_LAYER_1_SPEED,
    INITIAL_PARALLAX_LAYER_2_SPEED,
    INITIAL_PARALLAX_LAYER_3_SPEED,
    INITIAL_PLATFORM_SPEED,
    OBSTACLE_MAX_INTERVAL,
    OBSTACLE_MIN_INTERVAL,
    OBSTACLE_SPAWN_LOC_X,
    PARALLAX_LAYER_1_POS,
    PARALLAX_LAYER_2_POS,
    PARALLAX_LAYER_3_POS,
    PLATFORM_POSITION,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    UI_DIR,
)
from entities import Obstacle, Parallax, Player


class GameState(Enum):
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2


class Game:
    def __init__(
        self,
        player_run_frames: list[pygame.Surface],
        player_hop_frames: list[pygame.Surface],
        obstacle_images: list[pygame.Surface],
        parallax_images: list[pygame.Surface],
        platform_image: pygame.Surface,
        menu_image: pygame.Surface,
        scoreboard_image: pygame.Surface,
        jump_key_image: pygame.Surface,
        game_over_image: pygame.Surface,
        player_jump_sound: pygame.Sound,
    ) -> None:
        self.state = GameState.MENU
        self.score = 0.0
        self.prev_score = 0.0
        self.spawn_timer = 0.0
        self.next_spawn = random.uniform(OBSTACLE_MIN_INTERVAL, OBSTACLE_MAX_INTERVAL)
        self.score_text = pygame.font.Font(None, FONT_SIZE)
        self.score_text_surface = self.score_text.render(
            f"Score: {int(self.score)}", False, FONT_COLOR
        )

        self.obstacle_images = obstacle_images

        # UI
        self.menu_image = menu_image
        self.game_over_image = game_over_image
        self.scoreboard_image = scoreboard_image
        self.scoreboard_pos = scoreboard_image.get_frect(midtop=(SCREEN_WIDTH / 2, 8))
        print(self.scoreboard_pos.topleft)
        self.jump_key_image = jump_key_image
        self.jump_key_pos = jump_key_image.get_frect(
            midbottom=(SCREEN_WIDTH / 2, SCREEN_HEIGHT - 8)
        )
        print(self.jump_key_pos.topleft)

        # Groups
        self.updatables = pygame.sprite.Group()
        self.drawables = pygame.sprite.Group()
        self.obstacles = pygame.sprite.Group()

        # Spawner
        self.platform = Parallax(
            platform_image, PLATFORM_POSITION, INITIAL_PLATFORM_SPEED, self
        )

        self.parrallax_bgs = [
            Parallax(
                parallax_images[0],
                PARALLAX_LAYER_3_POS,
                INITIAL_PARALLAX_LAYER_3_SPEED,
                self,
            ),
            Parallax(
                parallax_images[1],
                PARALLAX_LAYER_2_POS,
                INITIAL_PARALLAX_LAYER_2_SPEED,
                self,
            ),
            Parallax(
                parallax_images[2],
                PARALLAX_LAYER_1_POS,
                INITIAL_PARALLAX_LAYER_1_SPEED,
                self,
            ),
            self.platform,
        ]
        self.player = Player(
            player_run_frames,
            player_hop_frames,
            self.platform.rect1.midtop,
            player_jump_sound,
            self.updatables,
            self.drawables,
        )
        self.game_state = GameState.MENU

    def update(self, dt):
        self.prev_score = self.score
        self.score += dt
        if int(self.score) > int(self.prev_score):
            self.prev_score = self.score
            self.score_text_surface = self.score_text.render(
                f"Score: {int(self.score)}", False, FONT_COLOR
            )
        self.spawn_obstacles(dt)

    def spawn_obstacles(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer >= self.next_spawn:
            self.spawn_timer = 0.0
            self.next_spawn = random.uniform(
                OBSTACLE_MIN_INTERVAL, OBSTACLE_MAX_INTERVAL
            )
            Obstacle(
                random.choice(self.obstacle_images),
                pygame.Vector2(OBSTACLE_SPAWN_LOC_X, self.platform.rect1.top),
                INITIAL_OBSTACLE_SPEED,
                self,
                self.updatables,
                self.drawables,
                self.obstacles,
            )


class GameUI(pygame.sprite.Sprite):
    def __init__(self, *group):
        self.add(*group)
        self.image = pygame.image.load(
            os.path.join(UI_DIR, GAME_SCOREBOARD_FILENAME)
        ).convert_alpha()
        self.rect = self.image.get_frect()
