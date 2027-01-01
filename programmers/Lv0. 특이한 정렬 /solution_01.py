# 24분 13초 오답
def solution(numlist, n):
    answer = []
    distance = []
    for x in numlist:
        distance.append(abs(n-x))
    
    d = dict(zip(numlist,distance))
    print(d)
    s = sorted(d.items(), key = lambda x: x[1])
    
    for i in range(len(numlist)):
        if i+1 < len(numlist) and s[i][1] != s[i+1][1]:
            answer.append(s[i][0])
        elif i+1 < len(numlist) and s[i][1] == s[i+1][1]:
            if s[i][0] < s[i+1][0]:
                temp = s[i]
                s[i] = s[i+1]
                s[i+1] = temp
                answer.append(s[i][0])
            else:
                answer.append(s[i][0])
    answer.append(s[len(numlist)-1][0])
            
    return answer
