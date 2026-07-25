def solution(babbling):
    sounds=["aya", "ye", "woo", "ma"]
    prev=''
    ans=0
    for word in babbling:
        prev=""
        while word:
            for sound in sounds:
                if word.startswith(sound) and sound!=prev:
                    prev=sound
                    word=word[len(sound):]
                    break
            else:
                break
        if word=='':
            ans+=1
    return ans
