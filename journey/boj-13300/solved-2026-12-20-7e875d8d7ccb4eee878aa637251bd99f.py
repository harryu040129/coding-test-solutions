import sys, math

input = sys.stdin.readline

n,k = map(int, input().strip().split())

li = [[0,0,0,0,0,0],[0,0,0,0,0,0]]

for _ in range(n):
    sex, grade = map(int, input().strip().split())
    li[sex][grade-1] += 1

cnt = 0
for i in range(6):
    cnt += math.ceil(li[0][i]/k) + math.ceil(li[1][i]/k)

print(cnt)