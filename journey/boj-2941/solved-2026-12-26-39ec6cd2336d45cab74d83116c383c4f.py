import sys

input = sys.stdin.readline

croat = input().strip()
li = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']
li_ = [chr(i) for i in range(ord('a'), ord('a')+26)]

li.extend(li_)

i=0
cnt=0
while i < len(croat):
    if i+3<=len(croat) and croat[i: i+3] in li:
        i += 3
        cnt += 1
    elif i+2<=len(croat) and croat[i:i+2] in li:
        i += 2
        cnt += 1
    else:
        i += 1
        cnt += 1

print(cnt)
            