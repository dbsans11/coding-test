from collections import deque

def solution(order):
    mainCon, subCon = deque([i for i in range(1, len(order) + 1)]), []
    cnt = 0
    
    for o in order:
        while mainCon and mainCon[0] < o:
            subCon.append(mainCon.popleft())
        
        if mainCon and mainCon[0] == o:
            cnt += 1
            mainCon.popleft()
        elif subCon and subCon[-1] == o:
            cnt += 1
            subCon.pop()
        else:
            break
    
    return cnt