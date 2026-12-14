import sys

input = sys.stdin.readline

n = int(input().strip())

li = list(map(int, input().strip().split()))

ans = int(input().strip())

li.sort() # list has to be sorted

left = 0
right = n-1
cnt = 0

while left < right:
    temp = li[left] + li[right]
    if temp < ans:
        left += 1
    elif temp > ans:
        right -= 1
    else:
        cnt += 1
        left += 1
        right -= 1

print(cnt)

