"""이것이 코딩 테스트다 3장 실전 문제: 1이 될 때까지."""

def main():
    n, k = map(int, input().split())
    
    answer = 0
    while n>=k:
        if n % k != 0:
            answer += (n % k)
            n = n - n % k
        else:
            n //= k
            answer += 1

    answer += (n-1)

    print(answer)

if __name__ == "__main__":
    main()
