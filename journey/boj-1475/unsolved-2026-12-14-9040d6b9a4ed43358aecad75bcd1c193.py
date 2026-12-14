import sys

input = sys.stdin.readline

number = input().strip()

dictionary_reset = {
    "0":0, "1":0, "2":0, "3":0,
    "4":0, "5":0, "6":0, "7":0,
    "8":0, "9":0
    }
dictionary = {
    "0":0, "1":0, "2":0, "3":0,
    "4":0, "5":0, "6":0, "7":0,
    "8":0, "9":0
    }

cnt = 1
for x in number:
    if dictionary[x] == 0:
        dictionary[x] += 1
    elif dictionary[x] == 1:
        if x == 6 and dictionary[9] == 0:
            dictionary[9] += 1
        elif x == 9 and dictionary[6] == 0:
            dictionary[6] += 1
        else:    
            cnt += 1
            dictionary = dictionary_reset.copy()

print(cnt)
 
