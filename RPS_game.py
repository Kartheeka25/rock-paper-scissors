import random

def play(player1, player2, num_games, verbose=False):
    p1_prev_play = ""
    p2_prev_play = ""
    results = {"p1": 0, "p2": 0, "tie": 0}

    for _ in range(num_games):
        p1_play = player1(p2_prev_play)
        p2_play = player2(p1_prev_play)

        p1_prev_play = p1_play
        p2_prev_play = p2_play

        if p1_play == p2_play:
            results["tie"] += 1
        elif (
            (p1_play == "R" and p2_play == "S") or
            (p1_play == "P" and p2_play == "R") or
            (p1_play == "S" and p2_play == "P")
        ):
            results["p1"] += 1
        else:
            results["p2"] += 1

    win_rate = results["p1"] / num_games * 100
    print("Player 1 win rate:", win_rate)

def quincy(prev_play):
    return random.choice(["R", "P", "S"])

def abbey(prev_play):
    return random.choice(["R", "P", "S"])

def kris(prev_play):
    return random.choice(["R", "P", "S"])

def mrugesh(prev_play):
    return random.choice(["R", "P", "S"])
