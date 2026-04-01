"""
This the testing file for my python library called pygamesense. My very first library.
Created By Muhil.
"""
# Importing my classes
from pygamesense.player import Player
from pygamesense.events import Event
from pygamesense.engine import GameEngine
# This is the first test the Player Class
p = Player("Hero")
print(p.name)
print(p.health)
print(p.score)
print(p.inventory)
"""
p.take_damage(20)
p.heal(10)
"""
p.add_item("Sword")
print(p.health)
print(p.inventory)
print()
# This here is the first test of the Event class
"""
event = Event("A monster is running towards you...", {"1": "Fight", "2": "Run", "3": "Hide"})
print(event.description)
print(event.choices)
result = event.options()
print(result)
"""
# This here is the first test of the Engine class along with the Player class.
def damage(player):
    player.take_damage(20)

def heal(player):
    player.heal(10)


# engine = GameEngine(p)
print(p.health)
# This is the second test of the Engine class along with the Player and Event class.
def damage_1(player):
    player.take_damage(40)

def heal_1(player):
    player.heal(15)
    
event1 = Event("You enter a room full of blind ghosts...", {"1": {"text":"Busting", "action": damage_1}, "2": {"text": "stealth", "action": heal_1}})
event2 = Event("You enter a hall with possessed statues marching towards you with weapons ...", {"1": {"text":"Break", "action": damage_1}, "2": {"text": "hide", "action": heal_1}})
event3 = Event("You enter a basement full of coffins and dead bodies rise up and start coming towards you ...", {"1": {"text":"Fight", "action": damage_1}, "2": {"text": "run", "action": heal_1}})

events = [event1, event2, event3]
engine = GameEngine(p, events)
for event in events:
    engine.run_event(event)
    if p.health <= 0:
        p.health = 0
        p.show_stats()
        print("Game over!")
        break
    
    p.show_stats()
else:
    print("You survived all events!")
    
print()
print("---Next testing---")
p.health = 100
# Now for further testing of the Engine class and with a few upgrades to it.
event_1 = Event("You enter a room full of blind ghosts...", {})
event_2 = Event("You enter a hall with possessed statues marching towards you with weapons ...", {})
event_3 = Event("You enter a basement full of coffins and dead bodies rise up and start coming towards you ...", {})

win = "win"
lose= "lose"
event_1.choices = {"1": {"text":"Busting", "action": damage_1, "next": event_3},
                   "2": {"text": "stealth", "action": heal_1, "next": event_2},
}
event_2.choices = {"1": {"text":"Break", "action": damage_1, "next": event_1},
                  "2": {"text": "run", "action": heal_1, "next": event_3}
}
event_3.choices = {"1": {"text":"Fight", "action": damage_1, "next": event_1}, "2": {"text": "run", "action": heal_1, "next": event_2}, "3": {"text": "Escape", "action": heal_1, "end": win}}

current_event = event_1
# This is the peak of testing Engine Class and all class combined.
while current_event:
    current_event = engine.run_event(current_event)
    if current_event == "win":
        print("You win!")
        break
    """
    if p.health <= 0:
        p.health = 0
        p.show_stats()
        print("Game over!")
        break
    """
    if current_event == "lose":
        print("Game over!")
        break
    p.show_stats()
# This is the final testing of all classes.
print("----- Final Testing------")
event_1 = Event("You enter a room full of blind ghosts...", {})
event_2 = Event("You enter a hall with possessed statues marching towards you with weapons ...", {})
event_3 = Event("You enter a basement full of coffins and dead bodies rise up and start coming towards you ...", {})

win = "win"
lose= "lose"
event_1.choices = {"1": {"text":"Busting", "action": damage_1},
                   "2": {"text": "stealth", "action": heal_1},
}
event_2.choices = {"1": {"text":"Break", "action": damage_1},
                  "2": {"text": "run", "action": heal_1}
}
event_3.choices = {"1": {"text":"Fight", "action": damage_1}, "2": {"text": "run", "action": heal_1}, "3": {"text": "Escape", "action": heal_1, "end": win}}

all_events = [event_1, event_2, event_3]
engine = GameEngine(p, all_events)
current_event = event_1
# This is the final of testing Engine Class and all classes combined.
while current_event:
    current_event = engine.run_event(current_event)
    if current_event == win:
        print("You win!")
        break
    """
    if p.health <= 0:
        p.health = 0
        p.show_stats()
        print("Game over!")
        break
    """
    if current_event == "lose":
        print("Game over!")
        break
    p.show_stats()



