def solution(n, k):
    numbers = ""
    while n:
        numbers += str(n % k)
        n //= k
    numbers = numbers[::-1].split('0')
    
    cnt = 0

    for num in numbers:
        if num and num != '1':
            num = int(num)
            for t in range(2, int(num ** (0.5)) + 1):
                if num % t == 0:
                    break
            else:
                cnt += 1
    
    return cnt
            
            