def save_score(name, score):
    try:
        with open("score.txt", "a") as f:
            f.write(f"{name}:{score}\n")
    except:
        print("Error saving score")


def show_leaderboard():
    try:
        with open("score.txt", "r") as f:
            data = f.readlines()
            scores = []

            for line in data:
                name, score = line.strip().split(":")
                scores.append((name, int(score)))

            scores.sort(key=lambda x: x[1], reverse=True)

            print("\n🏆 Leaderboard")
            for i, (name, score) in enumerate(scores[:5], start=1):
                print(f"{i}. {name} - {score}")
    except:
        print("No leaderboard data found")