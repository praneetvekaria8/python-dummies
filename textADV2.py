


def start():
    print('Welcome to the adventure!')
    print('You wake up in an ancient temple with two doors.')
    print('Do you choose the LEFT door or the RIGHT door?')
    choice = input('> ').strip().lower()

    if choice == 'left':
        left_door()
    elif choice == 'right':
        right_door()
    else:
        print('That is not a valid answer. Try again.')
        start()


def left_door():
    print('\nYou step through the left door and enter a dusty library.')
    print('Do you READ an old book, SEARCH the room, or exit to the GARDEN?')
    choice = input('> ').strip().lower()

    if choice == 'read':
        read_book()
    elif choice == 'search':
        secret_passage()
    elif choice == 'garden':
        garden()
    else:
        print('Invalid choice. Try again.')
        left_door()


def right_door():
    print('\nThe right door leads to a dimly lit hallway.')
    print('Do you WALK forward, TURN back, or CLIMB the stairway to the TOWER?')
    choice = input('> ').strip().lower()

    if choice == 'walk':
        hallway()
    elif choice == 'turn':
        print('\nYou try to turn back, but the door locks behind you.')
        print('You are trapped forever. GAME OVER.')
    elif choice == 'tower':
        tower()
    else:
        print('Invalid choice. Try again.')
        right_door()


def read_book():
    print('\nYou open a dusty book. Strange symbols glow on the pages.')
    print('Do you CONTINUE reading or CLOSE the book?')
    choice = input('> ').strip().lower()

    if choice == 'continue':
        print('\nThe symbols swirl and teleport you outside the temple.')
        print('YOU ESCAPED! YOU WIN!')
    elif choice == 'close':
        print('\nThe book explodes in a flash of light.')
        print('You vanish instantly. GAME OVER.')
    else:
        print('Invalid choice. Try again.')
        read_book()


def secret_passage():
    print('\nWhile searching the room, you find a secret passage.')
    print('Do you ENTER the passage or IGNORE it?')
    choice = input('> ').strip().lower()

    if choice == 'enter':
        print('\nThe passage leads to a treasure chamber filled with gold.')
        print('YOU WIN!')
    elif choice == 'ignore':
        print('\nYou turn away, but the floor collapses beneath you.')
        print('GAME OVER!')
    else:
        print('Invalid choice. Try again.')
        secret_passage()



def garden():
    print('\nYou step outside into an overgrown stone garden.')
    print('Do you EXPLORE deeper or RETURN to the library?')
    choice = input('> ').strip().lower()

    if choice == 'explore':
        print('\nYou discover a hidden gate that leads you safely out of the temple grounds.')
        print('YOU WIN!')
    elif choice == 'return':
        left_door()
    else:
        print('Invalid choice. Try again.')
        garden()



def hallway():
    print('\nYou walk down the hallway and hear footsteps behind you.')
    print('Do you RUN or HIDE?')
    choice = input('> ').strip().lower()

    if choice == 'run':
        print('\nYou sprint forward and burst through a door to freedom!')
        print('YOU WIN!')
    elif choice == 'hide':
        print('\nYou hide behind a statue, but a guard finds you.')
        print('GAME OVER!')
    else:
        print('Invalid choice. Try again.')
        hallway()


def tower():
    print('\nYou climb a spiral staircase to the top of the tower.')
    print('Do you SIGNAL for help or JUMP to escape?')
    choice = input('> ').strip().lower()

    if choice == 'signal':
        print('\nA rescue party sees you and arrives shortly after.')
        print('YOU WIN!')
    elif choice == 'jump':
        print('\nYou jump... and fall to your doom. GAME OVER.')
    else:
        print('Invalid choice. Try again.')
        tower()


start()

