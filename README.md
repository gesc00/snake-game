# Snake Game

A small Snake game built with Python and pygame. Guide the snake toward the red food, grow longer, and keep clear of the walls and your own tail.

## Requirements

- Python 3.6 or newer
- pygame 2.0 or newer
- A desktop environment that can open a game window

## Setup

Save the game code as `snake.py`, then open a terminal in that folder.

Install pygame:

```bash
python -m pip install "pygame>=2.0"
```

Start the game:

```bash
python snake.py
```

If your system uses `python3`, replace `python` with `python3` in both commands.

## Controls

| Key | Action |
| --- | --- |
| Up arrow or W | Move up |
| Down arrow or S | Move down |
| Left arrow or A | Move left |
| Right arrow or D | Move right |
| Space | Restart after the game ends |
| Esc | Quit |

You can also quit by closing the game window.

The snake moves automatically. Press a direction key to steer; you do not need to hold it down. You cannot reverse directly into yourself—for example, turn left while moving right.

## How to play

- The game starts immediately, with the snake moving right.
- Eat a red square to earn one point and grow by one segment.
- The snake gets faster every three points, up to a fixed speed limit.
- Hitting a wall or your own body ends the game.
- Filling the entire board wins the game.

Your score appears at the top of the window. After a loss or a win, press Space to start again with a new snake and a score of zero.

## Troubleshooting

### Python cannot find pygame

If you see `ModuleNotFoundError: No module named 'pygame'`, install pygame using the same Python command you use to start the game:

```bash
python -m pip install "pygame>=2.0"
```

### Python cannot find snake.py

Make sure the file is named `snake.py` and that your terminal is open in the folder containing it.

### No game window opens

The game needs a graphical display. Some online Python runners and headless environments cannot open pygame windows. Run it from a terminal in a desktop session instead.

## Notes

There is no pause button or saved high score. Restarting resets the current run, and closing the window does not save your score.
