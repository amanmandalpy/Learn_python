n = int(input())
score = list(map(int, input().split()))

uniq_score = set(score)
result = sorted(uniq_score)

print(result[-2])
