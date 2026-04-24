

player_name = ""
    
def start_game():
    global player_name

    print(f"\nHello, {player_name}! Your quest is to find the hidden treasure.")
    print("\nYou find yourself in a mysterious forest. What do you want to do?\n")
    print("-" * 40)
    print("1. Explore the dark forest")
    print("2. Enter the mysterious cave")
    print("3. Quit the game")
    print("-" * 40)
    choice = input("\nEnter your choice (1, 2, or 3): ")
    if choice == '1':    
        explore_forest()
    elif choice == '2':
        enter_cave()
    elif choice == '3':
        print("\n" + "="*50)
        print("Thanks for playing!")
        print("="*50 + "\n")
    else:
        print("\n⚠️  Invalid choice. Please try again.")
        start_game()        
  
def explore_forest():
    print("You have entered the dark forest! You see a path leading deeper into the woods.")
    print("-" * 40)
    print("1. Follow the path")
    print("2. Climb a tree to get a better view")
    print("-" * 40)
    choice = input("\nEnter your choice (1 or 2): ")
    if choice == '1':
        print("🎉 You follow the path and find a hidden treasure chest!")
        print("🎉 YOU WIN!")
        restart_game()
    elif choice == '2':
        print("💀 You climb the tree but lose your footing and fall.")
        print("💀 GAME OVER")
        restart_game()
    else:
        print("\n⚠️  Invalid choice. Please try again.")
        explore_forest()

def enter_cave():
    print("You have entered the mysterious cave! You see a glowing light in the distance.")
    print("-" * 40)
    print("1. Follow the light")
    print("2. Explore the cave further")
    print("-" * 40)
    choice = input("\nEnter your choice (1 or 2): ")
    if choice == '1':
        print("🎉 You follow the light and find a hidden treasure chest!")
        print("🎉 YOU WIN!")
        restart_game()
    elif choice == '2':
        print("💀 You explore the cave and get lost, running out of supplies.")
        print("💀 GAME OVER")
        restart_game()
    else:
        print("\n⚠️  Invalid choice. Please try again.")
        enter_cave()

def restart_game():
    print("Do you want to play again? (yes or no)")
    choice = input("\nEnter your choice (yes or no): ")
    if choice.lower() == 'yes':
        start_game()
    else:
        print("Thank you for playing!")
        print("Goodbye!")

if __name__ == "__main__":
    print("\n" + "="*50)
    print("Welcome to the Adventure Game!")
    print("="*50)
    player_name = input("\nWhat is your name, adventurer? ")
    start_game()    