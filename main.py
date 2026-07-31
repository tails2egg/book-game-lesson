from player import Player

def main():
    print("Welcome to the Python Text Adventure RPG!")
    player_name = input("Enter your hero's name: ").strip()
    if not player_name:
        player_name = "Adventurer"
        
    hero = Player(player_name)
    print(f"\nWelcome, {hero.name}! Your journey begins now...\n")

    while hero.is_alive():
        print("\nWhat would you like to do?")
        print("1. Check Status")
        print("2. Explore (Find an item)")
        print("3. Quit Game")
        
        choice = input("> ").strip()
        
        if choice == "1":
            hero.show_status()
        elif choice == "2":
            hero.add_item("Health Potion")
        elif choice == "3":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
