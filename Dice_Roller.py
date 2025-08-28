import random
import time


try:
    import winsound
    SOUND_ENABLED=True
except ImportError:
    SOUND_ENABLED=False

dice_faces = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"
    ),
    2: (
        "┌─────────┐",
        "│ ●       │",
        "│         │",
        "│       ● │",
        "└─────────┘"
    ),
    3: (
        "┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"
    ),
    4: (
        "┌─────────┐",
        "│ ●     ● │",
        "│         │",
        "│ ●     ● │",
        "└─────────┘"
    ),
    5: (
        "┌─────────┐",
        "│ ●     ● │",
        "│    ●    │",
        "│ ●     ● │",
        "└─────────┘"
    ),
    6: (
        "┌─────────┐",
        "│ ●     ● │",
        "│ ●     ● │",
        "│ ●     ● │",
        "└─────────┘"
    ),
}

def play_sound():
    if SOUND_ENABLED:
        winsound.Beep(700, 200)

def roll_dice():
    return random.randint(1, 6)

def print_dice(dice_values):
    
    dice_art=[dice_faces[val] for val in dice_values]

    
    for i in range(5):
        line=""
        for dice in dice_art:
            line+=dice[i] + "  " 
        print(line)



def main():
    roll_count=0
    print("Welcome to the Advanced Dice Roller Simulator!  :)")

    while True:
        choice=input("\nRoll how many dice? (1 or 2, or 'q' to quit): ").strip()

        if choice.lower()=='q':
            print(f"\nYou rolled the dice {roll_count} time(s). Goodbye! ;)")
            break

        if choice not in ('1', '2'):
            print(" X  Please enter 1, 2, or 'q' to quit.")
            continue

        num_dice=int(choice)

        
        print("Rolling the dice...\n")
        time.sleep(1)

        if SOUND_ENABLED:
            play_sound()

        dice_values=[roll_dice() for _ in range(num_dice)]
        print_dice(dice_values)
        print(f"\n You rolled: {', '.join(map(str, dice_values))}")

        roll_count+=1

if __name__=="__main__":
    main()
