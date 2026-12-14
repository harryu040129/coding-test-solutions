import sys

input = sys.stdin.readline

a = int(input())
b = int(input())
c = int(input())

temp = str(a*b*c)

li = [0 for i in range(10)]

for x in temp:
    li[int(x)] += 1

for x in li:
    print(x)