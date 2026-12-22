import sys, math

input = sys.stdin.readline

number = input().strip()

card = [0 for i in range(10)]

for x in number:
    card[int(x)] += 1

temp = math.ceil((card[6] + card[9])/2)

card[6] = temp
card[9] = temp

print(max(card))