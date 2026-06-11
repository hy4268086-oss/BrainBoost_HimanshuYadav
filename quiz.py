import json
import random
import time
from leaderboard import save_score



def start_quiz():
    name = input("Enter your name: ")
    score = 0

    try:
         with open("questions.json", "r") as f:
            questions = json.load(f)
    except Exception as e:
      print("Error loading questions:", e)
      return

    category = input("Choose category (gk/maths/riddle/logic): ").lower()

    filtered = [q for q in questions if q["category"] == category]

    if not filtered:
        print("No questions found!")
        return

    random.shuffle(filtered)

    for q in filtered:
        print("\n" + q["question"])

        for i, opt in enumerate(q["options"], start=1):
            print(f"{i}. {opt}")

        print("Enter 0 to quit | -1 to skip")
        print("⏳ You have 10 seconds!")

        # ⏳ timer start
        start_time = time.time()

        try:
            ans = int(input("Your answer: "))
        except:
            print("Invalid input")
            continue

        # ⏳ timer end
        end_time = time.time()

        # ❗ TIME CHECK (MOST IMPORTANT)
        if end_time - start_time > 10:
            print("⏰ Time's up! No marks ❌")
            continue

        # ❌ quit
        if ans == 0:
            print("Quiz exited ❌")
            break

        # ⏭️ skip
        if ans == -1:
            print("Skipped ⏭️")
            continue

        # invalid option
        if ans < 1 or ans > len(q["options"]):
            print("Invalid option")
            continue

        # ✅ answer check
        if q["options"][ans - 1] == q["answer"]:
            print("✅ Correct!")
            score += 10
        else:
            print("❌ Wrong!")

    print(f"\nFinal Score: {score}")
    save_score(name, score)