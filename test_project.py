#!/usr/bin/env python3
"""
Test file for Space Shooter Game - CS50P Final Project
Tests the main functions and classes of the space shooter game.
"""

import pytest
import pygame
from project import Player, Bullet, Enemy, Game, SCREEN_WIDTH, SCREEN_HEIGHT


# Initialize pygame for testing
pygame.init()


def test_player_initialization():
    """Test player initialization"""
    player = Player(100, 200)
    assert player.x == 100
    assert player.y == 200
    assert player.width == 50
    assert player.height == 40
    assert player.health == 3


def test_player_movement():
    """Test player movement"""
    player = Player(100, 100)

    # Test left movement
    player.move("left")
    assert player.x == 95

    # Test right movement
    player.move("right")
    assert player.x == 100

    # Test up movement
    player.move("up")
    assert player.y == 95

    # Test down movement
    player.move("down")
    assert player.y == 100


def test_player_boundary_constraints():
    """Test that player cannot move outside screen boundaries"""
    # Test left boundary
    player = Player(0, 100)
    player.move("left")
    assert player.x == 0

    # Test right boundary
    player = Player(SCREEN_WIDTH - 50, 100)
    player.move("right")
    assert player.x == SCREEN_WIDTH - 50

    # Test top boundary
    player = Player(100, 0)
    player.move("up")
    assert player.y == 0

    # Test bottom boundary
    player = Player(100, SCREEN_HEIGHT - 40)
    player.move("down")
    assert player.y == SCREEN_HEIGHT - 40


def test_bullet_initialization():
    """Test bullet initialization"""
    bullet = Bullet(100, 200)
    assert bullet.x == 100
    assert bullet.y == 200
    assert bullet.width == 5
    assert bullet.height == 10


def test_bullet_movement():
    """Test bullet movement"""
    bullet = Bullet(100, 200)
    result = bullet.update()
    assert bullet.y == 193  # Should move up by 7 pixels
    assert result is True  # Should still be on screen

    # Test bullet going off screen
    bullet.y = -20
    result = bullet.update()
    assert result is False  # Should be off screen


def test_enemy_initialization():
    """Test enemy initialization"""
    enemy = Enemy(150, 50)
    assert enemy.x == 150
    assert enemy.y == 50
    assert enemy.width == 40
    assert enemy.height == 30


def test_enemy_movement():
    """Test enemy movement"""
    enemy = Enemy(100, 50)
    result = enemy.update()
    assert enemy.y == 53  # Should move down by 3 pixels
    assert result is True  # Should still be on screen

    # Test enemy going off screen
    enemy.y = SCREEN_HEIGHT + 10
    result = enemy.update()
    assert result is False  # Should be off screen


def test_collision_detection():
    """Test collision rectangles"""
    player = Player(100, 100)
    bullet = Bullet(110, 90)
    enemy = Enemy(105, 95)

    player_rect = player.get_rect()
    bullet_rect = bullet.get_rect()
    enemy_rect = enemy.get_rect()

    # Test that rectangles have correct dimensions
    assert player_rect.width == 50
    assert player_rect.height == 40
    assert bullet_rect.width == 5
    assert bullet_rect.height == 10
    assert enemy_rect.width == 40
    assert enemy_rect.height == 30

    # Test collision detection
    assert player_rect.colliderect(enemy_rect) is True
    assert bullet_rect.colliderect(enemy_rect) is True


def test_game_initialization():
    """Test game initialization"""
    game = Game()
    assert game.score == 0
    assert game.running is True
    assert game.game_over is False
    assert len(game.bullets) == 0
    assert len(game.enemies) == 0
    assert game.player is not None


def test_game_shoot():
    """Test shooting mechanism"""
    game = Game()
    initial_bullet_count = len(game.bullets)
    game.shoot()
    assert len(game.bullets) == initial_bullet_count + 1


def test_game_spawn_enemy():
    """Test enemy spawning"""
    game = Game()
    initial_enemy_count = len(game.enemies)
    game.spawn_enemy()
    assert len(game.enemies) == initial_enemy_count + 1


def test_game_restart():
    """Test game restart functionality"""
    game = Game()
    game.score = 100
    game.game_over = True
    game.player.health = 0
    game.bullets.append(Bullet(100, 100))
    game.enemies.append(Enemy(200, 200))

    game.restart()

    assert game.score == 0
    assert game.game_over is False
    assert game.player.health == 3
    assert len(game.bullets) == 0
    assert len(game.enemies) == 0


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__])
