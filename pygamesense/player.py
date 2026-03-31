class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.score = 0
        self.inventory = []

    def take_damage(self, amount):
        self.health -= amount

    def heal(self, amount):
        self.health += amount

    def add_item(self, item):
        self.inventory.append(item)

    def show_stats(self):
        print("=== Player Stats ===")
        print(f"Health: {self.health}")
        print(f"Score: {self.score}")
        print(f"Items: {self.inventory}")
