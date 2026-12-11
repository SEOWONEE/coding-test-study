"""이것이 코딩 테스트다 3장 실전 문제: 큰 수의 법칙."""

def main():
    n, m, k = map(int, input().split())
    numbers = list(map(int, input().split()))

    # 여기에 풀이를 작성하고 결과를 print()로 출력한다.
    answer = 0
    numbers.sort(reverse = True)
    big1, big2 = numbers[0], numbers[1]
    
    while True:
        for i in range(k):
            if m == 0:
                break
            answer += big1
            m -= 1
        if m == 0:
            break
        answer += big2
        m -= 1

    print(answer)

if __name__ == "__main__":
    main()

