from quiz import start_quiz
from leaderboard import show_leaderboard

def main():
    while True:
        print("\n===== BrainBoost Quiz =====")
        print("1. Start Quiz")
        print("2. View Leaderboard")
        print("3. Exit")

        try:
            choice = int(input("Enter choice: "))
        except:
            print("Invalid input!")
            continue

        if choice == 1:
            start_quiz()
        elif choice == 2:
            show_leaderboard()
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()