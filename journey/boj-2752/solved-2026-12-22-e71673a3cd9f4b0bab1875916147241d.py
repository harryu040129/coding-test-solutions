import sys

input = sys.stdin.readline

li = list(map(int, input().strip().split()))

li.sort()

for x in li:
    print(x, end=' ')