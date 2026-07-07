def solution(s, n):
    ans = ''
    for x in s:
        if x == ' ':
            ans += ' '
        elif x.isupper():
            ans += chr((ord(x) - ord('A') + n) % 26 + ord('A'))
        else:
            ans += chr((ord(x) - ord('a') + n) % 26 + ord('a'))
    return ans
