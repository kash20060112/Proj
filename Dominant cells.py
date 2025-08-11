def count_dominant_cells(grid, rows, cols):
    dominant_count = 0
    directions = [(-1, -1), (-1, 0), (-1, 1),
                  (0, -1),          (0, 1),
                  (1, -1), (1, 0), (1, 1)]

    for i in range(rows):
        for j in range(cols):
            is_dominant = True
            for dx, dy in directions:
                ni, nj = i + dx, j + dy
                if 0 <= ni < rows and 0 <= nj < cols:
                    if grid[i][j] <= grid[ni][nj]:
                        is_dominant = False
                        break
            if is_dominant:
                dominant_count += 1

    return dominant_count

# Main
if __name__ == "__main__":
    rows = int(input())
    cols = int(input())
    grid = [list(map(int, input().split())) for _ in range(rows)]
    print(count_dominant_cells(grid, rows, cols))
