"""이것이 코딩 테스트다 4장 실전 문제 — 게임 개발."""
# solution_01 오답

def main():
    n, m = map(int, input().split())
    x, y, direction = map(int, input().split())
    terrain = [list(map(int, input().split())) for _ in range(n)]

    visited = [[0] * m for _ in range(n)]
    dic = {0:(-1,0), 
           1:(0,1), 
           2:(1,0), 
           3:(0,-1)
        } 
    
    visited[x][y] = 1
    cnt = 1
    move_fail = 0
    
    while True:
        # 왼쪽 회전
        direction = (direction-1) % 4 # 파이썬에서는 -1 % 4 = 3 기억!!
        dx, dy = dic[direction]

        nx = x + dx
        ny = y + dy

        # 전진
        # 맵의 외곽이 항상 바다라는 조건이 있으므로 0 <= nx < n, 0 <= ny < m 생략해도 됨!
        # 생략하지 않을거라면 범위조건을 가장 먼저 쓰는게 안전
        # if 0 <= nx < n and 0 <= ny < m and terrain[nx][ny] == 0 and not visited[nx][ny]:
        if terrain[nx][ny] == 0 and not visited[nx][ny]:
            x, y = nx, ny
            visited[x][y] = 1
            cnt += 1
            move_fail = 0
        else:
            move_fail += 1

        # 네 방향 모두 이동 불가능
        if move_fail == 4:
            nx = x - dx
            ny = y - dy

            # 뒤가 바다라면 종료
            if terrain[nx][ny] == 1:
                break

            # 후진
            x, y = nx, ny
            move_fail = 0
        
    print(cnt)
            
if __name__ == "__main__":
    main()
    
