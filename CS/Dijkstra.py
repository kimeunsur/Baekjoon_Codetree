def dijkstra(grid, start, goal):
    """
    grid: 2D list, grid[y][x] >= 0 이면 통과 가능, 그 값이 비용, -1이면 벽
    start, goal: (x, y)
    """
    w = len(grid[0])
    h = len(grid)

    sx, sy = start
    gx, gy = goal

    # 비용 테이블 (무한대로 초기화)
    INF = 10**18
    dist = {}
    dist[(sx, sy)] = 0

    came_from = {}

    # (현재까지 비용, x, y)
    heap = []
    heapq.heappush(heap, (0, sx, sy))

    while heap:
        cost, x, y = heapq.heappop(heap)

        # 이미 더 좋은 경로가 있으면 스킵
        if cost > dist.get((x, y), INF):
            continue

        # 목표 도착
        if (x, y) == (gx, gy):
            return reconstruct_path(came_from, (gx, gy))

        for nx, ny in get_neighbors(x, y, w, h):
            if grid[ny][nx] < 0:
                continue  # 벽

            step_cost = grid[ny][nx]  # 이 칸에 들어가는 비용
            new_cost = cost + step_cost

            if new_cost < dist.get((nx, ny), INF):
                dist[(nx, ny)] = new_cost
                came_from[(nx, ny)] = (x, y)
                heapq.heappush(heap, (new_cost, nx, ny))

    # 도달 불가
    return None
