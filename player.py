class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.max_hp = 100
        self.attack_power = 15
        self.inventory = []
        self.current_room = "Starting Cave"

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def add_item(self, item):
        self.inventory.append(item)
        print(f"-> Picked up: {item}")

    def show_status(self):
        print(f"\n--- {self.name}'s Status ---")
        print(f"HP: {self.hp}/{self.max_hp}")
        print(f"Attack: {self.attack_power}")
        print(f"Location: {self.current_room}")
        print(f"Inventory: {', '.join(self.inventory) if self.inventory else 'Empty'}")
        print("-" * 25)
