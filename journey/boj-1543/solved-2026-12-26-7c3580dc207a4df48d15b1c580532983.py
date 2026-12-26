import sys

input = sys.stdin.readline

word = input().strip()
target = input().strip()

i=0
add=len(target)
cnt=0
while i+add <= len(word):
    if target == word[i:i+add]: 
        cnt+=1
        i+=add
        continue
    i+=1

print(cnt)