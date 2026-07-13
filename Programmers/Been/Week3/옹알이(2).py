from itertools import groupby

def solution(babbling):
    words = ["aya", "ye", "woo", "ma"]
    answer = 0
    
    for word in babbling:
        for wd in words:
            word = word.replace(wd, wd + " ")
        parts = word.split()
        if all(p in words for p in parts) and len(parts) == len(list(groupby(parts))):
            answer += 1
            
    return answer