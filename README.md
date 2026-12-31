# Duck Season

A 2D duck-shooting arcade game built with Python and Pygame. Aim, shoot, build combos, collect power-ups, defeat boss ducks, and achieve the highest score before time runs out.

## Screenshots

### Main Menu

![Duck Season - Main Menu](docs/screenshots/Screenshot%20From%202026-12-30%2006-02-49.png)

### Gameplay

![Duck Season - Gameplay](docs/screenshots/Screenshot%20From%202026-12-30%2006-03-16.png)

### Duck Shooting

![Duck Season - Duck Shooting](docs/screenshots/Screenshot%20From%202026-12-30%2006-03-32.png)

### Power-ups and Special Gameplay

![Duck Season - Special Gameplay](docs/screenshots/Screenshot%20From%202026-12-30%2006-03-38.png)

### Game Over

![Duck Season - Game Over](docs/screenshots/Screenshot%20From%202026-12-30%2006-04-03.png)

## Features

- Three duck types with different point values: Mallard, Teal, and Golden.
- Animated ducks with custom-drawn graphics.
- Combo-based scoring system with multipliers up to 5x.
- Duck Frenzy mode with temporary unlimited ammunition and double points.
- Boss ducks that require multiple hits to defeat.
- Balloon power-ups:
  - Big Spread – increases the shooting hit area.
  - Slow Motion – slows down duck movement.
  - Extra Time – adds five seconds to the round.
- Golden ducks award bonus time when eliminated.
- Rush Hour mode with double points during the final 10 seconds.
- Six-shot magazine with a reload mechanic.
- Sound effects, particle effects, and animated visual feedback.
- Persistent high-score tracking.
- Four performance ranks: Duckling, Hunter, Sharpshooter, and Duck Legend.

## Controls

| Action | Control |
|---|---|
| Start game / Play again | `Space` |
| Shoot | Left Mouse Button |
| Reload | `R` or Right Mouse Button |
| Quit | Close the game window |

## Scoring

Different ducks award different points:

| Duck Type | Points |
|---|---:|
| Mallard | 10 |
| Teal | 20 |
| Golden | 50 |

Additional scoring mechanics include:

- Consecutive hits increase the combo multiplier, up to 5x.
- Missed shots deduct 2 points.
- Golden ducks add 5 seconds to the round.
- Rush Hour doubles points during the final 10 seconds.
- Duck Frenzy temporarily doubles points and removes ammunition limits.

## Technologies

- Python 3
- Pygame 2.6.1
- SDL
- Procedurally generated graphics and sound effects

## Requirements

- Python 3
- Pygame

## Installation and Running

### 1. Clone the repository

```bash
git clone https://github.com/Tamjid-Rsham/duck-hunt-python.git
cd duck-hunt-python
```

### 2. Install Pygame

```bash
python3 -m pip install pygame
```

### 3. Run the game

```bash
python3 shooting_game.py
```


### Using a Virtual Environment

1. Create a virtual environment:
```bash
python3 -m venv .venv
```

2. Activate the virtual environment on Linux/macOS:
```bash
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the game:
```bash
python3 shooting_game.py
```

**Requirements:** Python 3 and Pygame 2.6.1.

## Project Structure

```text
duck-hunt-python/
├── docs/
│   └── screenshots/
│       ├── Screenshot From 2026-12-30 06-02-49.png
│       ├── Screenshot From 2026-12-30 06-03-16.png
│       ├── Screenshot From 2026-12-30 06-03-32.png
│       ├── Screenshot From 2026-12-30 06-03-38.png
│       └── Screenshot From 2026-12-30 06-04-03.png
├── shooting_game.py
├── duck_best.txt
└── README.md
```

## High Score

The game stores the best score locally in `duck_best.txt`. The file is updated automatically when a new high score is achieved.

## Author

**Tamjid-Rsham**

GitHub: [Tamjid-Rsham](https://github.com/Tamjid-Rsham)
