# Assets Directory

This directory contains all the game assets for the Space Shooter game.

## Directory Structure

```txt
assets/
├── images/          # Image files (sprites, backgrounds, etc.)
│   ├── player.png   # Player spaceship sprite (recommended: 50x40 pixels)
│   ├── enemy.png    # Enemy spaceship sprite (recommended: 40x30 pixels)
│   ├── bullet.png   # Bullet sprite (recommended: 5x10 pixels)
│   └── background.png # Background image (recommended: 800x600 pixels)
└── sounds/          # Sound files (effects, music, etc.)
    ├── shoot.wav    # Shooting sound effect
    ├── explosion.wav # Enemy destruction sound
    ├── hit.wav      # Player hit sound
    └── background_music.ogg # Background music (optional)
```

## Asset Requirements

### Images

- **Format**: PNG files with transparency support
- **Player Ship**: 50x40 pixels (blue triangle currently used as placeholder)
- **Enemy Ship**: 40x30 pixels (red rectangle currently used as placeholder)
- **Bullet**: 5x10 pixels (yellow rectangle currently used as placeholder)
- **Background**: 800x600 pixels (optional, black background is current default)

### Sounds

- **Format**: WAV or OGG files
- **Shooting**: Short sound effect (< 1 second)
- **Explosion**: Medium sound effect (< 2 seconds)
- **Hit**: Short impact sound (< 1 second)
- **Background Music**: Looping music file (optional)

## Where to Find Free Assets

### Images

- [OpenGameArt.org](https://opengameart.org/) - Free game assets
- [itch.io](https://itch.io/game-assets) - Free and paid game assets
- [Kenney.nl](https://kenney.nl/assets) - High-quality free game assets
- [Pixabay](https://pixabay.com/) - Free images (search for "spaceship", "space", etc.)

### Sounds

- [Freesound.org](https://freesound.org/) - Free sound effects
- [Zapsplat](https://www.zapsplat.com/) - Free sound effects (requires account)
- [OpenGameArt.org](https://opengameart.org/) - Also has sound effects
- [Pixabay](https://pixabay.com/music/) - Free music and sound effects

## Usage Notes

- The current game works perfectly with simple colored shapes (no images required)
- Assets are optional - they will enhance the visual/audio experience but aren't necessary
- If you add image assets, you'll need to modify the draw() methods in the Player, Enemy, and Bullet classes
- Sound assets require additional pygame mixer setup in the main game code
- All assets should be placed in their respective subdirectories for organization
