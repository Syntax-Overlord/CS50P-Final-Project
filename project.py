#!/usr/bin/env python3
"""
Space Shooter Game - CS50P Final Project
A simple space shooter game using pygame-ce where the player controls a spaceship
and shoots at incoming enemies while avoiding collisions.
"""

import pygame
import random
import sys
import os
from typing import List, Tuple, Optional


# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Game constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Game settings
PLAYER_SPEED = 5
BULLET_SPEED = 7
ENEMY_SPEED = 3
ENEMY_SPAWN_RATE = 30  # Lower = more frequent spawning
STAR_COUNT = 100  # Number of background stars

# Asset paths
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")


def load_image(filename: str) -> Optional[pygame.Surface]:
    """Load an image with error handling"""
    try:
        path = os.path.join(IMAGES_DIR, filename)
        image = pygame.image.load(path).convert_alpha()
        return image
    except pygame.error:
        print(f"Warning: Could not load image {filename}")
        return None


def load_sound(filename: str) -> Optional[pygame.mixer.Sound]:
    """Load a sound with error handling"""
    try:
        path = os.path.join(SOUNDS_DIR, filename)
        sound = pygame.mixer.Sound(path)
        return sound
    except pygame.error:
        print(f"Warning: Could not load sound {filename}")
        return None


def load_font(filename: str, size: int) -> pygame.font.Font:
    """Load a font with fallback to default"""
    try:
        path = os.path.join(IMAGES_DIR, filename)
        return pygame.font.Font(path, size)
    except pygame.error:
        print(f"Warning: Could not load font {filename}, using default")
        return pygame.font.Font(None, size)


class Star:
    """Background star for visual effect"""

    def __init__(self, x: int, y: int, speed: float):
        self.x = x
        self.y = y
        self.speed = speed
        self.image = load_image("star.png")
        if self.image:
            self.width = self.image.get_width()
            self.height = self.image.get_height()
        else:
            self.width = 2
            self.height = 2

    def update(self) -> bool:
        """Update star position, return False if star goes off screen"""
        self.y += self.speed
        return self.y < SCREEN_HEIGHT + self.height

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the star on the screen"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), 1)


class Explosion:
    """Explosion animation class"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.frame = 0
        self.animation_speed = 1
        self.frames = []

        # Load explosion frames
        for i in range(21):  # 0-20 frames
            frame = load_image(f"explosion/{i}.png")
            if frame:
                self.frames.append(frame)

    def update(self) -> bool:
        """Update explosion animation, return False when finished"""
        self.frame += self.animation_speed
        return self.frame < len(self.frames) * 2  # Slow down animation

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the explosion frame"""
        frame_index = self.frame // 2  # Slow down animation
        if 0 <= frame_index < len(self.frames):
            frame = self.frames[frame_index]
            # Center the explosion
            x = self.x - frame.get_width() // 2
            y = self.y - frame.get_height() // 2
            screen.blit(frame, (x, y))


class Player:
    """Player spaceship class"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.speed = PLAYER_SPEED
        self.health = 3
        self.image = load_image("player.png")

        if self.image:
            self.width = self.image.get_width()
            self.height = self.image.get_height()
        else:
            self.width = 50
            self.height = 40

    def move(self, direction: str) -> None:
        """Move player in specified direction"""
        if direction == "left" and self.x > 0:
            self.x -= self.speed
        elif direction == "right" and self.x < SCREEN_WIDTH - self.width:
            self.x += self.speed
        elif direction == "up" and self.y > 0:
            self.y -= self.speed
        elif direction == "down" and self.y < SCREEN_HEIGHT - self.height:
            self.y += self.speed

    def get_rect(self) -> pygame.Rect:
        """Get collision rectangle for the player"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the player on the screen"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            # Fallback to simple triangle shape
            points = [
                (self.x + self.width // 2, self.y),  # Top point
                (self.x, self.y + self.height),  # Bottom left
                (self.x + self.width, self.y + self.height),  # Bottom right
            ]
            pygame.draw.polygon(screen, BLUE, points)


class Bullet:
    """Player bullet class"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.speed = BULLET_SPEED
        self.image = load_image("laser.png")

        if self.image:
            self.width = self.image.get_width()
            self.height = self.image.get_height()
        else:
            self.width = 5
            self.height = 10

    def update(self) -> bool:
        """Update bullet position, return False if bullet goes off screen"""
        self.y -= self.speed
        return self.y > -self.height

    def get_rect(self) -> pygame.Rect:
        """Get collision rectangle for the bullet"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the bullet on the screen"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, YELLOW, (self.x, self.y, self.width, self.height))


class Enemy:
    """Enemy spaceship class"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.speed = ENEMY_SPEED
        self.image = load_image("meteor.png")

        if self.image:
            self.width = self.image.get_width()
            self.height = self.image.get_height()
        else:
            self.width = 40
            self.height = 30

    def update(self) -> bool:
        """Update enemy position, return False if enemy goes off screen"""
        self.y += self.speed
        return self.y < SCREEN_HEIGHT

    def get_rect(self) -> pygame.Rect:
        """Get collision rectangle for the enemy"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def get_rect(self) -> pygame.Rect:
        """Get collision rectangle for the enemy"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the enemy on the screen"""
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))


class Game:
    """Main game class"""

    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Space Shooter - CS50P Final Project")
        self.clock = pygame.time.Clock()

        # Load custom font
        self.font = load_font("Oxanium-Bold.ttf", 36)
        self.small_font = load_font("Oxanium-Bold.ttf", 24)

        # Load sounds
        self.laser_sound = load_sound("laser.wav")
        self.explosion_sound = load_sound("explosion.wav")
        self.damage_sound = load_sound("damage.ogg")

        # Set volume levels
        if self.laser_sound:
            self.laser_sound.set_volume(0.3)
        if self.explosion_sound:
            self.explosion_sound.set_volume(0.5)
        if self.damage_sound:
            self.damage_sound.set_volume(0.4)

        # Load and play background music
        try:
            music_path = os.path.join(SOUNDS_DIR, "game_music.wav")
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)  # Loop forever
        except pygame.error:
            print("Warning: Could not load background music")

        # Game objects
        self.player = Player(SCREEN_WIDTH // 2 - 25, SCREEN_HEIGHT - 60)
        self.bullets: List[Bullet] = []
        self.enemies: List[Enemy] = []
        self.stars: List[Star] = []
        self.explosions: List[Explosion] = []

        # Game state
        self.score = 0
        self.running = True
        self.game_over = False
        self.enemy_spawn_counter = 0
        self.star_spawn_counter = 0

        # Initialize stars
        for _ in range(STAR_COUNT):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            speed = random.uniform(0.5, 2.0)
            self.stars.append(Star(x, y, speed))

    def handle_events(self) -> None:
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.shoot()
                elif event.key == pygame.K_r and self.game_over:
                    self.restart()
                elif event.key == pygame.K_q:
                    self.running = False

    def handle_input(self) -> None:
        """Handle continuous key presses"""
        if not self.game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.player.move("left")
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.player.move("right")
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.player.move("up")
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.player.move("down")

    def shoot(self) -> None:
        """Create a new bullet"""
        bullet_x = self.player.x + self.player.width // 2 - 2
        bullet_y = self.player.y
        self.bullets.append(Bullet(bullet_x, bullet_y))

        # Play laser sound
        if self.laser_sound:
            self.laser_sound.play()

    def spawn_enemy(self) -> None:
        """Spawn a new enemy at random position"""
        enemy_x = random.randint(0, SCREEN_WIDTH - 40)
        enemy_y = -30
        self.enemies.append(Enemy(enemy_x, enemy_y))

    def spawn_star(self) -> None:
        """Spawn a new star at random position"""
        star_x = random.randint(0, SCREEN_WIDTH)
        star_y = -10
        speed = random.uniform(0.5, 2.0)
        self.stars.append(Star(star_x, star_y, speed))

    def update_bullets(self) -> None:
        """Update all bullets and remove off-screen ones"""
        self.bullets = [bullet for bullet in self.bullets if bullet.update()]

    def update_enemies(self) -> None:
        """Update all enemies and remove off-screen ones"""
        self.enemies = [enemy for enemy in self.enemies if enemy.update()]

    def update_stars(self) -> None:
        """Update all stars and remove off-screen ones"""
        self.stars = [star for star in self.stars if star.update()]

    def update_explosions(self) -> None:
        """Update all explosions and remove finished ones"""
        self.explosions = [
            explosion for explosion in self.explosions if explosion.update()
        ]

    def check_collisions(self) -> None:
        """Check for collisions between game objects"""
        player_rect = self.player.get_rect()

        # Check bullet-enemy collisions
        for bullet in self.bullets[:]:
            bullet_rect = bullet.get_rect()
            for enemy in self.enemies[:]:
                enemy_rect = enemy.get_rect()
                if bullet_rect.colliderect(enemy_rect):
                    # Create explosion at enemy position
                    explosion_x = enemy.x + enemy.width // 2
                    explosion_y = enemy.y + enemy.height // 2
                    self.explosions.append(Explosion(explosion_x, explosion_y))

                    # Play explosion sound
                    if self.explosion_sound:
                        self.explosion_sound.play()

                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += 10
                    break

        # Check player-enemy collisions
        for enemy in self.enemies:
            enemy_rect = enemy.get_rect()
            if player_rect.colliderect(enemy_rect):
                # Create explosion at collision
                explosion_x = enemy.x + enemy.width // 2
                explosion_y = enemy.y + enemy.height // 2
                self.explosions.append(Explosion(explosion_x, explosion_y))

                # Play damage sound
                if self.damage_sound:
                    self.damage_sound.play()

                self.player.health -= 1
                self.enemies.remove(enemy)
                if self.player.health <= 0:
                    self.game_over = True

    def update(self) -> None:
        """Update game state"""
        if not self.game_over:
            self.handle_input()
            self.update_bullets()
            self.update_enemies()
            self.update_stars()
            self.update_explosions()
            self.check_collisions()

            # Spawn enemies
            self.enemy_spawn_counter += 1
            if self.enemy_spawn_counter >= ENEMY_SPAWN_RATE:
                self.spawn_enemy()
                self.enemy_spawn_counter = 0

            # Spawn stars occasionally to maintain starfield
            self.star_spawn_counter += 1
            if self.star_spawn_counter >= 10:  # Spawn stars more frequently
                self.spawn_star()
                self.star_spawn_counter = 0

    def draw(self) -> None:
        """Draw everything on the screen"""
        self.screen.fill(BLACK)

        if not self.game_over:
            # Draw stars first (background)
            for star in self.stars:
                star.draw(self.screen)

            # Draw game objects
            self.player.draw(self.screen)
            for bullet in self.bullets:
                bullet.draw(self.screen)
            for enemy in self.enemies:
                enemy.draw(self.screen)

            # Draw explosions on top
            for explosion in self.explosions:
                explosion.draw(self.screen)

            # Draw UI
            score_text = self.font.render(f"Score: {self.score}", True, WHITE)
            self.screen.blit(score_text, (10, 10))

            health_text = self.font.render(f"Health: {self.player.health}", True, WHITE)
            self.screen.blit(health_text, (10, 50))
        else:
            # Draw game over screen
            game_over_text = self.font.render("GAME OVER!", True, RED)
            score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
            restart_text = self.font.render(
                "Press R to restart or Q to quit", True, WHITE
            )

            # Center the text
            game_over_rect = game_over_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50)
            )
            score_rect = score_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            )
            restart_rect = restart_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
            )

            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)

        pygame.display.flip()

    def restart(self) -> None:
        """Restart the game"""
        self.player = Player(SCREEN_WIDTH // 2 - 25, SCREEN_HEIGHT - 60)
        self.bullets = []
        self.enemies = []
        self.explosions = []
        self.score = 0
        self.game_over = False
        self.enemy_spawn_counter = 0
        self.star_spawn_counter = 0

        # Restart background music
        try:
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass

    def run(self) -> None:
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


def main() -> None:
    """Main function to start the game"""
    try:
        game = Game()
        game.run()
    except pygame.error as e:
        print(f"Pygame error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
