"""이것이 코딩 테스트다 10장 실전 문제 — 커리큘럼."""


def main():
    n = int(input())
    durations = []
    prerequisites = []
    for _ in range(n):
        duration, *requirements, _ = map(int, input().split())
        durations.append(duration)
        prerequisites.append(requirements)

    # 여기에 풀이를 작성하고 결과를 print()로 출력한다.


if __name__ == "__main__":
    main()
