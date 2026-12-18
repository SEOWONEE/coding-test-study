"""이것이 코딩 테스트다 4장 실전 문제 — 왕실의 나이트."""
# 15분 18초
def main():
    position = input().strip()
    cnt = 0
    col = {'a':1, 'b':2, 'c':3, 'd':4, 'e':5, 'f':6, 'g':7, 'h':8}
    directions = [(-1,-2), (1,-2), (-1,2), (1,2), (-2,1), (-2,-1), (2,1), (2,-1)]

    for dx, dy in directions:
        nx, ny = 0, 0
        nx = int(position[1]) + dx
        ny = int(col[position[0]] + dy)

        if 1 <= nx <= 8 and 1 <= ny <= 8:
            cnt += 1
    
    print(cnt)

if __name__ == "__main__":
    main()
