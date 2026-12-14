# 1475 방 번호

https://acmicpc.net/problem/1475

- 유형: 배열과 빈도표
- 날짜: 2026-12-14
- 기록: practice / solved
- 공식 판정: accepted
- 힌트: True
- 풀이 시간: 82초
- 실패 원인: 
- 복잡도: 

## 풀이 노트

math.ceil을 사용해서 6번과 9번에 대한 값의 처리에 대한 insight를 얻었다. 
- 6번 카드와 9번 카드는 서로 바꿔 써도 무방함으로, 두개 카드의 합계를 2로 나눈 값을 올림한 값을 사용한다.
추가로, dictionary의 값을 비교하려면 .values()를 붙인다.

