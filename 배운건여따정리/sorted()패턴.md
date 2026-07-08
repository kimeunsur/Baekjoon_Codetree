# 길이순
sorted(arr, key=len)

# 숫자의 절댓값순
sorted(arr, key=abs)

# 문자열의 n번째 문자순
sorted(strings, key=lambda x: x[n])

# 문자열 n번째 문자 → 문자열 자체
sorted(strings, key=lambda x: (x[n], x))

# 두 번째 값 기준
sorted(arr, key=lambda x: x[1])

# 두 번째 값 내림차순
sorted(arr, key=lambda x: x[1], reverse=True)
