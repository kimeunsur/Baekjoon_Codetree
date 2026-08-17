좋아. 이 부분은 **`Counter` 자체의 기능**과 **Counter가 아닌 일반 자료구조 함수**가 섞여 있어서 헷갈리는 거야.

일단 `Counter`를 중심으로 코테에서 자주 쓰는 것들을 **중요도 순서대로** 정리해볼게.

---

# 1. `Counter()` — 빈도 세기

```python
from collections import Counter

c = Counter("banana")
```

결과를 개념적으로 보면:

```python
{'b': 1, 'a': 3, 'n': 2}
```

즉,

```python
c['a']  # 3
c['b']  # 1
c['z']  # 0
```

`Counter`는 **딕셔너리처럼 사용**할 수 있어.

---

# 2. `.elements()` ⭐

이게 네가 헷갈린다고 한 부분.

```python
c = Counter("aabcc")
```

그러면:

```python
c
# {'a': 2, 'b': 1, 'c': 2}
```

여기서:

```python
c.elements()
```

는

> **Counter가 세고 있던 원래 원소들을 다시 하나씩 꺼내준다.**

그래서:

```python
list(c.elements())
```

결과:

```python
['a', 'a', 'b', 'c', 'c']
```

즉,

```text
Counter
a → 2
b → 1
c → 2

        ↓ elements()

a a b c c
```

### 왜 `list()`를 붙였을까?

`elements()` 자체는 리스트가 아니라 **이터레이터(iterator)**를 반환해.

그래서 눈으로 보고 싶으면:

```python
list(c.elements())
```

라고 하는 거야.

---

# 3. `.keys()` ⭐

이건 `Counter`만의 기능이 아니라 **딕셔너리에도 있는 기능**이야.

```python
c = Counter("aabcc")
```

```python
c.keys()
```

은

```text
a
b
c
```

즉,

> **어떤 종류의 값들이 존재하는가?**

를 가져오는 거야.

```python
list(c.keys())
# ['a', 'b', 'c']
```

### `.keys()`와 `.elements()` 차이

이거 진짜 중요해.

```python
c = Counter("aabcc")
```

| 코드 | 결과 |
|---|---|
| `c.keys()` | `a, b, c` |
| `c.elements()` | `a, a, b, c, c` |

**개수까지 유지하느냐의 차이**야.

---

# 4. `.values()`

각 값의 **개수만** 가져와.

```python
c.values()
```

```python
[2, 1, 2]
```

즉:

```text
a → 2
b → 1
c → 2
```

에서 숫자만 가져오는 것.

```python
list(c.values())
# [2, 1, 2]
```

---

# 5. `.items()` ⭐⭐⭐

이건 코테에서 엄청 중요해.

```python
c.items()
```

하면:

```python
('a', 2)
('b', 1)
('c', 2)
```

즉 **키와 값을 동시에 가져오는 것**이야.

그래서 이런 식으로 많이 써.

```python
for char, count in c.items():
    print(char, count)
```

결과:

```text
a 2
b 1
c 2
```

### `keys`, `values`, `items` 관계

```python
c.keys()
```

→ `a, b, c`

```python
c.values()
```

→ `2, 1, 2`

```python
c.items()
```

→ `('a',2), ('b',1), ('c',2)`

이 세 개는 **딕셔너리에서도 똑같이 사용**해.

---

# 6. `most_common()` ⭐⭐⭐

Counter에서 특히 중요한 기능.

```python
c = Counter("banana")
```

```python
c.most_common()
```

결과:

```python
[('a', 3), ('n', 2), ('b', 1)]
```

많이 나온 순서대로 정렬해줘.

### 상위 1개만

```python
c.most_common(1)
```

```python
[('a', 3)]
```

### 상위 2개

```python
c.most_common(2)
```

```python
[('a', 3), ('n', 2)]
```

코테에서

> 가장 많이 등장하는 원소

같은 문제가 나오면 바로 떠올리면 돼.

---

# 7. `set()` ⭐⭐⭐

이건 **Counter의 함수가 아니야.**

네가 봤던:

```python
set(common)
```

에서 `set()`은 파이썬의 **집합 자료형을 만드는 함수**야.

예를 들어:

```python
common = ['a', 'a', 'b', 'c', 'c']

set(common)
```

결과:

```python
{'a', 'b', 'c'}
```

중복을 제거해.

---

## 그래서 숫자 짝꿍에서

```python
common = Counter(X) & Counter(Y)
```

예를 들어:

```python
common = Counter({'0': 3})
```

이면

```python
set(common)
```

결과:

```python
{'0'}
```

그래서:

```python
if set(common) == {'0'}:
```

는

> **공통으로 존재하는 숫자의 종류가 0 하나뿐인가?**

를 확인하는 코드야.

---

# 8. `set()`의 핵심 용도

### 중복 제거

```python
nums = [1, 1, 2, 2, 3]

set(nums)
# {1, 2, 3}
```

### 존재 여부 확인

```python
if 3 in set(nums):
    ...
```

### 두 집합의 교집합

```python
a = {1, 2, 3}
b = {2, 3, 4}

a & b
# {2, 3}
```

### 합집합

```python
a | b
# {1, 2, 3, 4}
```

이것도 코테에서 엄청 많이 나와.

---

# 9. `Counter`끼리 `&` ⭐⭐⭐

이건 `set`의 `&`와 비슷해 보이지만 **조금 다르다.**

```python
a = Counter("aabbc")
b = Counter("abccc")
```

```python
a & b
```

결과:

```python
Counter({'a': 1, 'b': 1, 'c': 1})
```

각 원소의 **최소 개수**를 가져와.

```text
       a   b   c
a      2   2   1
b      1   1   3
----------------
최소   1   1   1
```

그래서:

```python
Counter(X) & Counter(Y)
```

는 숫자 짝꿍 문제에서

> 두 문자열에서 만들 수 있는 공통 숫자를 개수까지 계산

하는 데 아주 적합한 거야.

---

# 10. `Counter`끼리 `+`, `-`도 가능

이것도 알아두면 좋아.

```python
a = Counter("aab")
b = Counter("abc")
```

### `+`

```python
a + b
```

각 개수를 더해.

```python
Counter({'a': 3, 'b': 2, 'c': 1})
```

### `-`

```python
a - b
```

개수를 빼.

```python
Counter({'a': 1})
```

음수가 되는 것은 기본적으로 결과에서 제거돼.

---

# 11. 지금 단계에서 이것만 외워

너는 지금 파이썬을 다시 익히면서 코테 준비 중이니까 처음부터 모든 기능을 외울 필요 없어.

### 🔥 Counter 필수

```python
from collections import Counter

c = Counter("banana")
```

| 코드 | 의미 |
|---|---|
| `c['a']` | a가 몇 개? |
| `c.keys()` | 어떤 원소들이 있어? |
| `c.values()` | 각각 몇 개 있어? |
| `c.items()` | 원소와 개수를 같이 |
| `c.elements()` | 개수만큼 원소를 다시 펼치기 |
| `c.most_common()` | 많이 나온 순서대로 |
| `c1 & c2` | 공통 원소 + 최소 개수 |
| `c1 + c2` | 개수 합치기 |
| `c1 - c2` | 개수 빼기 |

### 🔥 Counter와 같이 자주 쓰는 것

```python
set(x)
```

→ 중복 제거 / 종류 확인

```python
list(x)
```

→ 이터레이터 등을 리스트로 변환

```python
sorted(x)
```

→ 정렬

```python
''.join(x)
```

→ 문자열로 합치기

---

## 마지막으로 이 관계를 머릿속에 넣어두면 좋아

```text
Counter("aabcc")
       │
       ├── keys()     → a, b, c
       │
       ├── values()   → 2, 1, 2
       │
       ├── items()    → (a,2), (b,1), (c,2)
       │
       ├── elements() → a, a, b, c, c
       │
       └── most_common()
                       → (a,2), (c,2), (b,1)
```

그리고

```text
set()
  ↓
중복 제거 / 종류 확인

list()
  ↓
리스트로 변환

sorted()
  ↓
정렬

join()
  ↓
문자열로 합치기
```

**특히 `keys()` vs `elements()` 차이**를 확실히 이해하는 게 중요해.  
`keys()`는 **종류만**, `elements()`는 **개수를 반영해서 실제 원소를 다시 펼친다**고 기억하면 돼.
