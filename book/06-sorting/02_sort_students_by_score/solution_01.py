"""이것이 코딩 테스트다 6장 실전 문제 — 성적이 낮은 순서로 학생 출력하기."""


def main():
    n = int(input())
    students = []
    for _ in range(n):
        name, score = input().split()
        students.append((name, int(score)))

    # 여기에 풀이를 작성하고 결과를 print()로 출력한다.


if __name__ == "__main__":
    main()
