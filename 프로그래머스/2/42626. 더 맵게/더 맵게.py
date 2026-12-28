import heapq

def solution(scoville, K):
    heapq.heapify(scoville)
    
    cnt = 0
    while 1:
        if scoville[0] >= K:
            return cnt
        
        if len(scoville) <= 1:
            return -1
        
        heapq.heappush(scoville, heapq.heappop(scoville) + heapq.heappop(scoville) * 2)
        cnt+=1