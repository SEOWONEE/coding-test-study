def main():
    n, m = map(int, input().split())
    cards = [list(map(int, input().split())) for _ in range(n)]

    answer = 0
    for x in cards:
        answer = min(x) if min(x) > answer else answer

    print(answer)

if __name__ == "__main__":
    main()
