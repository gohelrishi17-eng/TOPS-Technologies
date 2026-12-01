import csv

def creat_scores():
    file = open("gaming_scores.csv", "w")
    data = csv.writer(file)

    data.writerow(["player", "game", "score"])

    data.writerow(["Rishi", "GTA v", 2500])
    data.writerow(["Bipin", "free fire", 1000])
    data.writerow(["shreya", "BGMI", 100])

    file.close()
    print("Gaming records created succcessfully!")

def show_scores():
    file = open("gaming_scores.csv", "r")
    data = csv.reader(file)

    for row in data:
        print(row)

    file.close

def add_scores(player, game, score):
    file = open("gaming_scores.csv", "a")
    data = csv.writer(file) 

    data.writerow([player, game, score])

    file.close()
    print("New gaming score added!")

creat_scores()

print("\n🎮 GAMING LEADERBOARD")
show_scores()

add_scores("Jay", "GTA V", 1500)
add_scores("radha", "ludo", 898)
print("\n🏆 UPDATED LEADERBOARD")
show_scores()
          