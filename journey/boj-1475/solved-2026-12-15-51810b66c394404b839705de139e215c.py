import sys, math

input = sys.stdin.readline

number = input().strip()

li = {}

li['6'] = 0
li['9'] = 0

for x in number:
    if x in li:
        li[x] += 1
    else:
        li[x] = 1

li['6'] = li['9'] = math.ceil((li['6']+li['9'])/2)

print(max(li.values()))