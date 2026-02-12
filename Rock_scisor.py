import random
import os

os.system("")  # for color support in Windows

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    END = '\033[0m'

choices = ['rock', 'paper', 'scissors']

# ---------------- LOAD HIGH SCORE ----------------
def load_high_score():
    try:
        with open("highscore.txt", "r") as file:
            return int(file.read())
    except:
        return 0

def save_high_score(score):
    with open("highscore.txt", "w") as file:
        file.write(str(score))

high_score = load_high_score()

human_score = 0
computer_score = 0
round_number = 1

print(Colors.BLUE + "\n🎮 Rock Paper Scissors - Best of 5 🎮\n" + Colors.END)
print(f"🏆 Current High Score: {high_score}\n")

# ---------------- GAME LOOP ----------------
while human_score < 3 and computer_score < 3:

    print(Colors.YELLOW + f"--- Round {round_number} ---" + Colors.END)

    human = input("Enter rock, paper, or scissors: ").lower()

    if human not in choices:
        print(Colors.RED + "Invalid input! Try again.\n" + Colors.END)
        continue

    # Simple AI logic
    if random.random() < 0.4:
        counter = {'rock': 'paper', 'paper': 'scissors', 'scissors': 'rock'}
        computer = counter[human]
    else:
        computer = random.choice(choices)

    print("Computer chose:", computer)

    if human == computer:
        print(Colors.BLUE + "It's a draw!\n" + Colors.END)

    elif ((human == 'rock' and computer == 'scissors') or
          (human == 'paper' and computer == 'rock') or
          (human == 'scissors' and computer == 'paper')):
        print(Colors.GREEN + "You win this round!\n" + Colors.END)
        human_score += 1
    else:
        print(Colors.RED + "Computer wins this round!\n" + Colors.END)
        computer_score += 1

    print(Colors.YELLOW + f"Score => You: {human_score} | Computer: {computer_score}\n" + Colors.END)

    round_number += 1

# ---------------- FINAL RESULT ----------------
print(Colors.BLUE + "\n🏆 Final Result 🏆" + Colors.END)

if human_score > computer_score:
    print(Colors.GREEN + "You won the game!\n" + Colors.END)

    # 💾 Update High Score
    if human_score > high_score:
        print(Colors.YELLOW + "🎉 New High Score Achieved!" + Colors.END)
        save_high_score(human_score)
    else:
        print(f"High Score remains: {high_score}")

else:
    print(Colors.RED + "Computer won the game!\n" + Colors.END)
