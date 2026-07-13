from collections import Counter
def solution(N, stages):
    counter = Counter(stages)
    total = len(stages)
    fail_rate = {}

    for stage in range(1, N+1):
        if total == 0:
            fail_rate[stage] = 0
        else:
            fail_rate[stage] = counter[stage] / total
        total -= counter[stage]

    return sorted(fail_rate, key=lambda x: fail_rate[x], reverse=True)
    