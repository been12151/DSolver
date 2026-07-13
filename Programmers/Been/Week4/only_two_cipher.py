def solution(s, skip, index):
    answer = ''
    for i in s:
        value = ord(i)
        moved = 0
        while moved < index:
            value += 1
            if value > ord('z'):
                value = ord('a')
            if chr(value) not in skip:
                moved += 1
        answer += chr(value)
        
    return answer