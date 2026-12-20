n = int(input())

for i in range(n):
    arr1 = [0] * 26
    arr2 = [0] * 26
    chk = 0
    word1, word2 = list(map(str, input().split()))
    for j in range(len(word1)):
        arr1[ord(word1[j]) - ord('a')] += 1 # idx 계산
    for j in range(len(word2)):
        arr2[ord(word2[j]) - ord('a')] += 1
    for j in range(26):
        if (arr1[j] != arr2[j]):
            chk = 1
            break
    if (chk == 0):
        print("Possible")
    else:
        print("Impossible")