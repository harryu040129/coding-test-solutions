import sys

input = sys.stdin.readline

n = int(input().strip())

li = list(map(int, input().strip().split()))

target = int(input().strip())

li.sort()

left = 0
right = n-1
cnt = 0

while left < right:
    temp = li[left] + li[right]

    if temp < target:
        left += 1
    elif temp > target:
        right -= 1
    else:
        cnt += 1
        left += 1
        right -= 1

print(cnt)