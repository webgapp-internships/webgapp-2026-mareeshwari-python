def score(score_list):
    total = 0
    highest = score_list[0]
    for mark in score_list:
        total += mark
        if mark > highest:
             highest = mark
    return total, highest
marks = [93, 88, 76, 47, 99]
total_score, highest_score = score(marks)
print("total:", total_score)
print("highest:", highest_score)
        