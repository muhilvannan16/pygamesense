import random
class GameEngine:
    def __init__(self, player, events):
        self.player = player
        self.events = events

    def run_event(self, event):
        result = event.options()
        if result is None:
            return None
        
        action = result.get("action")
        if action:
            action(self.player)
        else:
            print("Nothing happens.....")
            
        if "end" in result:
            return result.get("end")
        if self.player.health <= 0:
            return "lose"

        next_event = result.get("next")
        if next_event:
            return next_event

        else:
            rand_event = random.choice(self.events)
            return rand_event
        
        
