def isPrime(n):
    if n == 2:
        return 1
    
    if n == 1 or n % 2 == 0:
        return 0
    
    for t in range(3, int(n ** (0.5)) + 1, 2):
        if n % t == 0:
            return 0
    
    return 1


def solution(n, k):
    numbers = ""
    
    while n:
        numbers += str(n % k)
        n //= k
    
    numbers = numbers[::-1].split('0')
    cnt = 0

    for num in numbers:
        cnt += isPrime(int(num)) if num else 0
    
    return cnt