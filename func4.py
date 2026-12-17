def score(score_list):
    total = 0
    highest = score_list[0]
    lowest = score_list[0]
    for mark in score_list:
        total += mark
        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark
    return total, highest, lowest
mark1 = [93, 88, 76, 47, 99]
mark2= [45, 67,89, 100, 56]
total_score1, highest_score1, lowest_score1 = score(mark1)
total_score2, highest_score2, lowest_score2 = score(mark2)
print("total:", total_score1)
print("highest:", highest_score1)
print("lowest:", lowest_score1)
print("total:", total_score2)
print("highest:", highest_score2)
print("lowest:", lowest_score2)