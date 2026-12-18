"""이것이 코딩 테스트다 4장 실전 문제 — 왕실의 나이트."""

def main():
    position = input()
    cnt = 0
    x = int(position[1])
    y = ord(position[0]) - ord('a') + 1
  
    directions = [(-1,-2), (1,-2), (-1,2), (1,2), (-2,1), (-2,-1), (2,1), (2,-1)]

    for dx, dy in directions:
        nx, ny = 0, 0
        nx = x + dx
        ny = y + dy

        if 1 <= nx <= 8 and 1 <= ny <= 8:
            cnt += 1
    
    print(cnt)

if __name__ == "__main__":
    main()
