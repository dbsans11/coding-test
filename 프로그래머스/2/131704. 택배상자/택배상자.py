def solution(order):
    mainCon, subCon, cnt = 1, [], 0
    
    for o in order:
        while mainCon < o:
            subCon.append(mainCon)
            mainCon += 1
        
        if mainCon == o:
            cnt += 1
            mainCon += 1
        elif subCon and subCon[-1] == o:
            cnt += 1
            subCon.pop()
        else:
            break
    
    return cnt