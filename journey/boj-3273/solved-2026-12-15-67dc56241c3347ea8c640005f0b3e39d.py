import sys

input = sys.stdin.readline

n = int(input().strip())

li = list(map(int, input().strip().split()))
li.sort()

target = int(input().strip())

left = 0
right = n-1
cnt = 0

while left<right:
    temp = li[left] + li[right]
    if temp == target:
        cnt += 1
        left += 1
        right -= 1
    elif temp < target:
        left += 1
    else:
        right -= 1

print(cnt)