# pygamesense

![PyPI version](https://img.shields.io/pypi/v/pygamesense)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A simple text-based game engine for event-driven gameplay.

---

## Installation

```bash
pip install pygamesense
```

---

## Features

* Player system (health, inventory, score)
* Event-based decision system
* Game engine with actions and outcomes
* Win/Lose conditions

---

## Example

```python
from pygamesense.player import Player
from pygamesense.events import Event
from pygamesense.engine import GameEngine

player = Player("Hero")
engine = GameEngine(player, [])

print(player.name)
```

---

## Author

Muhilvannan Elavazhagan


## License
MIT License © 2026 Muhilvannan Elavazhagan
