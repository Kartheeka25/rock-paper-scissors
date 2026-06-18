import random

def player(prev_play, opponent_history=[], play_order={}):
    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) == 0:
        return "R"

    if len(opponent_history) > 2:
        last_two = "".join(opponent_history[-3:-1])

        if last_two not in play_order:
            play_order[last_two] = {"R": 0, "P": 0, "S": 0}

        # only count valid moves
        play_order[last_two][opponent_history[-1]] += 1

    if len(opponent_history) >= 2:
        last_two = "".join(opponent_history[-2:])

        if last_two in play_order:
            prediction = max(play_order[last_two],
                             key=play_order[last_two].get)
        else:
            prediction = random.choice(["R", "P", "S"])
    else:
        prediction = random.choice(["R", "P", "S"])

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    return counter[prediction]
