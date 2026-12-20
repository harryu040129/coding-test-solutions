import sys

input = sys.stdin.readline

a = input().strip()
b = input().strip()

cnt = [0 for _ in range(26)]

for x in a:
    cnt[ord(x)-ord('a')] += 1
for x in b:
    cnt[ord(x)-ord('a')] -= 1

print(sum(abs(x) for x in cnt))