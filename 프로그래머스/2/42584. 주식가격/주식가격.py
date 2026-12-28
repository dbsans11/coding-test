def solution(prices):
    answer, st = list(range(len(prices)-1, -1, -1)), []
    
    for idx, price in enumerate(prices):
        while st and prices[st[-1]] > price:
            temp = st.pop()
            answer[temp] = idx - temp
        st.append(idx)
            
    return answer