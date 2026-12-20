import sys

input = sys.stdin.readline

N, K = map(int, input().split())

dictionary = {}
cnt = 0

for _ in range(N):
    sex, grade = map(int, input().split())

    if (sex, grade) in dictionary and dictionary[(sex, grade)] < K:
        dictionary[(sex, grade)] += 1
    else:
        cnt += 1
        dictionary[(sex, grade)] = 1

print(cnt)