pygamesense


A simple text-based game engine for event-driven gameplay.

Installation
pip install pygamesense


Features
Player system (health, inventory, score)
Event-based decision system
Game engine with actions and outcomes
Win/Lose conditions

Example
from pygamesense.player import Player
from pygamesense.events import Event
from pygamesense.engine import GameEngine

player = Player("Hero")
engine = GameEngine(player, [])
print(player.name)

Author
Muhilvannan Elavazhagan
