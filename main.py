import asyncio
import glob
import os
import platform
import sys

import pygame

from config import (
    AUDIO_DIR,
    BASE_BG_COLOR,
    BGM_AUDIO_FILENAME,
    CREDITS_FONT_COLOR,
    CREDITS_FONT_SIZE,
    CREDITS_POS,
    FPS,
    GAME_JUMP_KEY_FILENAME,
    GAME_OVER_FILENAME,
    GAME_SCOREBOARD_FILENAME,
    JUMP_AUDIO_FILENAME,
    JUMP_KEY_TEXT_LOC,
    MENU_FILENAME,
    OBSTACLE_DIR,
    OBSTACLE_LOG_FILENAME,
    OBSTACLE_MUSHROOM_FILENAME,
    OBSTACLE_ROCK_FILENAME,
    PARALLAX_DIR,
    PARALLAX_LAYER_1_FILENAME,
    PARALLAX_LAYER_2_FILENAME,
    PARALLAX_LAYER_3_FILENAME,
    PLATFORM_FILENAME,
    PLAYER_DIR,
    PLAYER_JUMP_PATTERN,
    PLAYER_RUN_PATTERN,
    SCORE_TEXT_LOC,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    UI_DIR,
)
from game import Game, GameState

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
if sys.platform == "emscripten":
    platform.window.canvas.style.imageRendering = "pixelated"

player_run_frames = [
    pygame.image.load(frame)
    for frame in sorted(glob.glob(os.path.join(PLAYER_DIR, PLAYER_RUN_PATTERN)))
]
player_hop_frames = [
    pygame.image.load(frame).convert_alpha()
    for frame in sorted(glob.glob(os.path.join(PLAYER_DIR, PLAYER_JUMP_PATTERN)))
]
obstacle_images = [
    pygame.image.load(
        os.path.join(OBSTACLE_DIR, OBSTACLE_ROCK_FILENAME)
    ).convert_alpha(),
    pygame.image.load(
        os.path.join(OBSTACLE_DIR, OBSTACLE_LOG_FILENAME)
    ).convert_alpha(),
    pygame.image.load(
        os.path.join(OBSTACLE_DIR, OBSTACLE_MUSHROOM_FILENAME)
    ).convert_alpha(),
]
parallax_images = [
    pygame.image.load(
        os.path.join(PARALLAX_DIR, PARALLAX_LAYER_3_FILENAME)
    ).convert_alpha(),
    pygame.image.load(
        os.path.join(PARALLAX_DIR, PARALLAX_LAYER_2_FILENAME)
    ).convert_alpha(),
    pygame.image.load(
        os.path.join(PARALLAX_DIR, PARALLAX_LAYER_1_FILENAME)
    ).convert_alpha(),
]
platform_image = pygame.image.load(
    os.path.join(PARALLAX_DIR, PLATFORM_FILENAME)
).convert()
menu_image = pygame.image.load(os.path.join(UI_DIR, MENU_FILENAME)).convert()
scoreboard_image = pygame.image.load(
    os.path.join(UI_DIR, GAME_SCOREBOARD_FILENAME)
).convert_alpha()
jump_key_image = pygame.image.load(
    os.path.join(UI_DIR, GAME_JUMP_KEY_FILENAME)
).convert_alpha()
game_over_image = pygame.image.load(os.path.join(UI_DIR, GAME_OVER_FILENAME)).convert()
player_jump_sound = pygame.mixer.Sound(os.path.join(AUDIO_DIR, JUMP_AUDIO_FILENAME))
audio_credits = pygame.font.Font(None, CREDITS_FONT_SIZE).render(
    """Audio Credits
Music: "cute & silly rpg music pack" by chajamakesmusic (CC BY 4.0)
SFX: "Cute & Cozy - UI SFX" by Case Portman Audio
""",
    False,
    CREDITS_FONT_COLOR,
)
audio_credits_pos = CREDITS_POS


# Start
async def main():

    running = True

    game = Game(
        player_run_frames,
        player_hop_frames,
        obstacle_images,
        parallax_images,
        platform_image,
        menu_image,
        scoreboard_image,
        jump_key_image,
        game_over_image,
        player_jump_sound,
    )

    pygame.mixer.init()
    pygame.mixer.music.load(os.path.join(AUDIO_DIR, BGM_AUDIO_FILENAME))
    pygame.mixer.music.play(loops=-1)

    while running:
        dt = clock.tick(FPS) / 1000
        await asyncio.sleep(0)

        # updates
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and (
                game.state == GameState.MENU or game.state == GameState.GAME_OVER
            ):
                if event.key == pygame.K_y:
                    game = Game(
                        player_run_frames,
                        player_hop_frames,
                        obstacle_images,
                        parallax_images,
                        platform_image,
                        menu_image,
                        scoreboard_image,
                        jump_key_image,
                        game_over_image,
                        player_jump_sound,
                    )
                    game.state = GameState.PLAYING
                elif event.key == pygame.K_n:
                    game.state = GameState.MENU
        if game.state == GameState.PLAYING:
            game.update(dt)

            for parallax_bg in game.parrallax_bgs:
                parallax_bg.update(dt)
            for obstacle in game.obstacles:
                if obstacle.rect.colliderect(game.player.rect):
                    game.state = GameState.GAME_OVER
            game.updatables.update(dt)

        # draw
        match game.state:
            case GameState.PLAYING:
                screen.fill(BASE_BG_COLOR)
                for parallax_bg in game.parrallax_bgs:
                    parallax_bg.draw(screen)
                game.drawables.draw(screen)
                screen.blit(game.scoreboard_image, game.scoreboard_pos)
                screen.blit(game.jump_key_image, game.jump_key_pos)
                screen.blit(
                    game.player.jump_key_text_surface,
                    game.player.jump_key_text_surface.get_frect(
                        midbottom=JUMP_KEY_TEXT_LOC
                    ),
                )
                screen.blit(
                    game.score_text_surface,
                    game.score_text_surface.get_frect(midtop=SCORE_TEXT_LOC),
                )
            case GameState.MENU:
                screen.blit(game.menu_image)
                screen.blit(audio_credits, audio_credits_pos)
            case GameState.GAME_OVER:
                screen.blit(
                    game.game_over_image,
                )
                screen.blit(game.scoreboard_image, game.scoreboard_pos)
                screen.blit(
                    game.score_text_surface,
                    game.score_text_surface.get_frect(midtop=SCORE_TEXT_LOC),
                )
                screen.blit(audio_credits, audio_credits_pos)

        pygame.display.flip()

    pygame.quit()


asyncio.run(main())
