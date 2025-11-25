

def start(): 
    print('Welcome to this adventure!')
    print('You awaken in a jungle.There are 2 paths ahead.')
    print('Do you want to go LEFT or RIGHT?')
    choice = input('>').strip().lower()
    if choice =='LEFT':
        left_path()
    elif choice == 'RIGHT':
        right_path()
    else:
        print('Thats not a valid answer. Try again')
        start() 


def left_path(): 
    print('\nYou stroll down the left path and find a small cottage.')
    print('Do you ENTER the cottage or WALK past it?')
    choice = input('>').strip().lower()
    if choice == 'ENTER':
        cottage()
    elif choice == 'WALK':
        forest()
    else:
        print('Invalid choice.Try again.')
        left_path() 


def right_path():
    print('/nThe right path leads to a river.')
    print('Do you SWIM across or FOLLOW the river?')
    choice = input('>').strip().lower()
    if choice == 'SWIM':
        print('You begin to swim...but the current is too strong.')
        print('You are swept away. GAME OVER.')
    elif choice == 'FOLLOW':
        print('\nYou follow the river and find a bridge leading to a village.')
        print('You are safe. You WIN')
    else:
        print('Invalid choice.')
        right_path()


def cottage():
    print("\nThe cottage is dark and quiet.")
    print("Do you LOOK around or LEAVE?")

    choice = input("> ").strip().lower()

    if choice == "look":
        print("\nYou find a map! This helps you escape the jungle.")
        print("YOU WIN!")
    elif choice == "leave":
        print("\nYou walk away and get lost in the jungle.")
        print("GAME OVER!")
    else:
        print("Invalid choice.")
        cottage()


def forest():
    print("\nYou continue walking and hear growling behind you.")
    print("Do you RUN or STAND still?")

    choice = input("> ").strip().lower()

    if choice == "RUN":
        print("\nYou escape the danger and find a path that leads home.")
        print("YOU WIN!")
    elif choice == "STAND":
        print("\nA bear emerges… and you're killed. GAME OVER!")
    else:
        print("Invalid choice.")
        forest()


start() 



