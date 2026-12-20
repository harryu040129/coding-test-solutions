import sys

input = sys.stdin.readline

n = int(input().strip())

li = list(map(int, input().strip().split()))

target = int(input().strip())

cnt = 0
for x in li:
    if target==x:
        cnt += 1

print(cnt)