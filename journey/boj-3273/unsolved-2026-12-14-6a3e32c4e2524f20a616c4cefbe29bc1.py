import sys

input = sys.stdin.readline

n = int(input().strip())

li = list(map(int, input().strip().split()))

ans = int(input().strip())

cnt = 0
for i in range(n):
    for j in range(n-1,i,-1):
        if li[i] + li[j] == ans:
            cnt += 1

print(cnt)

