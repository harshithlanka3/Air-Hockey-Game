# Air Hockey Simulation

A single-player Pygame project built with my HackGT team. Move your mouse to defend the right goal against a computer opponent. The first player to score three goals wins.

## Run locally

Use Python 3.11 and a desktop display. Create a virtual environment from the repository root.

```sh
python -m venv .venv
```

Activate it with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in PowerShell. Then run

```sh
python -m pip install -r requirements.txt
python hockey_game.py
```

| Control | Action |
| --- | --- |
| Mouse | Move the red striker on the right half of the rink |
| P / U | Pause / resume |
| Esc | Exit the game |

The computer’s score appears on the left and yours on the right. Run the script again for another match.

[hockey_game.py](hockey_game.py) handles puck movement, collisions, the opponent and scoring. Keep `field_newst.jpg` and `air-hockey.png` beside the script so it can load the rink and window icon.
