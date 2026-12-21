"""이것이 코딩 테스트다 4장 실전 문제 — 게임 개발."""
# 1시간 35분
# 파이썬 튜터 도움받음

def main():
    n, m = map(int, input().split())
    x, y, direction = map(int, input().split())
    terrain = [list(map(int, input().split())) for _ in range(n)]

    visited = [[0] * m for _ in range(n)]
    dic = {0:(-1,0), 1:(0,1), 2:(1,0), 3:(0,-1)} #상우좌하/북동남서
    
    visited[x][y] = 1
    cnt = 1
    e = 0
    
    while True:
        if e > 4:
            break
        d = dic[3 if direction == 0 else direction -1]
        nx = x + d[0]
        ny = y + d[1]
        direction = 3 if direction == 0 else direction -1
        if terrain[nx][ny] != 1 and not visited[nx][ny] and 0 <= nx <= n-1 and 0 <= ny <= m-1:
            x, y = nx, ny
            visited[x][y] = 1
            cnt += 1
            e = 0
        e += 1
    print(cnt)
            
if __name__ == "__main__":
    main()
