"""이것이 코딩 테스트다 4장 실전 문제 — 게임 개발."""


def main():
    n, m = map(int, input().split())
    row, col, direction = map(int, input().split())
    terrain = [list(map(int, input().split())) for _ in range(n)]

    visited = [0] * m for _ in range(n)
    d = {0:(-1,0), 1:(0,1), 2:(1,0), 3:(0,-1)}
    # 여기에 풀이를 작성하고 결과를 print()로 출력한다.


if __name__ == "__main__":
    main()
