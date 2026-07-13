def solution(k, m, score):
    answer = 0
    box = []
    new_score = sorted(score, reverse = True)
    for i in range(0, len(new_score), m):
        if i+m <= len(new_score):
            box.append(new_score[i:i+m])
    for i in range(len(box)):
        answer += min(box[i]) * len(box[i])
    return answer