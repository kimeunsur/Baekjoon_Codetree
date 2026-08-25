def solution(schedules, timelogs, startday):
    n=len(schedules)
    initial=startday
    ans=0
    for sche, timelog in zip(schedules,timelogs):
        limit_time=(sche//100)*60+(sche%100)+10
        is_ok=True
        for i, time in enumerate(timelog):
            day=(startday+i)%7
            if day>5:
                continue
            actual=(time//100)*60+(time%100)
            if actual>limit_time:
                is_ok=False
                break
        if is_ok:
            ans+=1
    return ans
