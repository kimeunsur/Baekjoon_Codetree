좋아. 이건 코테 실력 확 올라가는 “for문 → 한 줄 패턴 변환” 핵심 7개만 딱 정리해줄게.

⸻

🔥 코테 필수 “한 줄 변환 패턴 7개”

⸻

1️⃣ 카운트 (if + cnt)

❌ 기본

cnt = 0
for x in arr:
    if x > 10:
        cnt += 1

✅ 변환

sum(x > 10 for x in arr)

👉 True = 1, False = 0

⸻

2️⃣ 조건 만족하는 값만 합

❌

total = 0
for x in arr:
    if x % 2 == 0:
        total += x

✅

sum(x for x in arr if x % 2 == 0)

⸻

3️⃣ 리스트 만들기 (append)

❌

res = []
for x in arr:
    res.append(x * 2)

✅

[x * 2 for x in arr]

⸻

4️⃣ 이중 for (2차원 배열)

❌

res = []
for row in arr:
    temp = []
    for x in row:
        temp.append(x + 1)
    res.append(temp)

✅

[[x + 1 for x in row] for row in arr]

⸻

5️⃣ 조건 필터링 리스트

❌

res = []
for x in arr:
    if x > 0:
        res.append(x)

✅

[x for x in arr if x > 0]

⸻

6️⃣ 문자열 처리

❌

res = ""
for c in s:
    if c.isdigit():
        res += c

✅

"".join(c for c in s if c.isdigit())

⸻

7️⃣ “전체 만족 여부” (any / all)

✔ 하나라도 True

any(x > 10 for x in arr)

✔ 전부 True

all(x > 0 for x in arr)

⸻

🧠 핵심 사고 방식 (제일 중요)

이걸 외우는 게 아니라 이렇게 생각해야 함:

👉 패턴 변환 공식

상황	변환
cnt += 1	sum(…)
append	[ … ]
2중 loop	[[ … ]]
조건 필터	[… if …]
존재 검사	any
전체 검사	all

