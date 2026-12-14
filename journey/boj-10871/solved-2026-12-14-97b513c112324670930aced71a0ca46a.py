import sys

input = sys.stdin.readline

N,X = map(int, input().strip().split())
li = list(map(int, input().strip().split()))

for x in li:
    if x<X:
        print(x, end=" ")
