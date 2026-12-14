import sys, math

input = sys.stdin.readline

number = input().strip()

cards = {
    "0":0, "1":0, "2":0, "3":0,
    "4":0, "5":0, "6":0, "7":0,
    "8":0, "9":0
}

for x in number:
    cards[x] += 1

cards["6"] = math.ceil(((cards["6"]+cards["9"])/2))
cards["9"] = cards["6"]

print(max(cards.values()))