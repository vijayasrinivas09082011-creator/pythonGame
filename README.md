# Python Game
This is my python game where you are a knight fighting endless waves of orcs.
## Built with only pygame, the game has instructions built in where you can view before you start and during the game

![Game Screenshot](screenshots/gameplay.png)

[web demo](https://vijayasrinivas09082011-creator.github.io/pythonGame/) this is a bit slow, for best results download the game
- After playing, you need to re open the link to play again

# Controls
1. Move - Arrow Keys or WASD, both work
2. Dash - Click space to dash in the direction you are moving
3. Attack - Left Click
4. Pause - Left Click on Pause Button

# How to Play
1. Run main.py
2. Click play
3. Defeat endless waves of enemies

# Disclaimers
Balancing the game, making the animations, and adding the cooldown bars were all difficult so their still might be bugs
## Links to all sprites
- [Player and Enemy Sprites](https://zerie.itch.io/tiny-rpg-character-asset-pack)
- [Apple Sprite](https://santigou.itch.io/apple-sprite)
- [Background](https://app.leonardo.ai/generation/image/seamless-2d-pixel-art-ground-tile-top-down-view-1eb6b4ec-fc14-4ce0-b67d-e1b134e28a6d)
- The help screen was ai

# Development
1. Make sure python and pip are installed 
2. Clone to device  ```https://github.com/vijayasrinivas09082011-creator/pythonGame.git```
3. Make sure project directory is correct
```text
pythonGame/
├── main.py
├── player.py
├── enemy.py
├── game_utils.py
├── README.md
├── start_screen.py
├── sprites/
│   ├── player/
│   ├── enemies/
│   ├── the rest of the sprites, bg, apple, how to play, pause/play
└── screenshots/
    └── gameplay.png
```
4. Make sure you are in pythonGame and run this command `pip install pygame-ce`
5. When done run `pip list` and under packages you should see pygame
6. Go into main.py and run it or in you terminal type `python main.py`

