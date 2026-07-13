def solution(s):
    answer = 0
    cnt = 0
    std = 0
    
    for i in s:
        if cnt == 0:
            std = i
            answer += 1
        
        if i == std:
            cnt += 1
        else:
            cnt -= 1
    
    return answer