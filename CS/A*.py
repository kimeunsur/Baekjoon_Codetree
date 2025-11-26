import heapq

def reconstruct_path(came_from, current):
    """시작점→목표점 경로를 역추적해서 리스트로 반환"""
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path

def a_star(start, goal, neighbors_fn, h_fn):
    """
    A* 알고리즘 일반형
    - start: 시작 노드 (예: (x, y))
    - goal:  목표 노드
    - neighbors_fn(node): 인접 노드 리스트와 이동 비용을 돌려주는 함수
                          -> [(이웃노드, 비용), ...]
    - h_fn(node, goal): 휴리스틱 함수 h(n)
    """
    open_heap = []              # (f_score, g_score, node) 최소 힙
    heapq.heappush(open_heap, (0, 0, start))

    came_from = {}              # 최적 경로 상에서의 이전 노드
    g_score = {start: 0}        # 시작점에서 각 노드까지의 현재 최선 비용

    closed_set = set()          # 이미 확정된 노드 집합

    while open_heap:
        # f_score가 가장 작은 노드 팝
        f, g, current = heapq.heappop(open_heap)

        # 목표에 도달하면 경로 반환
        if current == goal:
            return reconstruct_path(came_from, current)

        if current in closed_set:
            continue
        closed_set.add(current)

        # 이웃 노드 탐색
        for neighbor, cost in neighbors_fn(current):
            tentative_g = g_score[current] + cost

            # 기존 g_score가 더 좋은 경우는 스킵
            if neighbor in g_score and tentative_g >= g_score[neighbor]:
                continue

            # 더 좋은 경로 발견
            came_from[neighbor] = current
            g_score[neighbor] = tentative_g
            f_score = tentative_g + h_fn(neighbor, goal)
            heapq.heappush(open_heap, (f_score, tentative_g, neighbor))

    # 경로가 없을 때
    return None


# ========= 예시: 격자(grid)에서 4방향 이동 A* =========

# 0: 이동 가능, 1: 벽(이동 불가)
grid = [
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
]

ROWS = len(grid)
COLS = len(grid[0])

def in_bounds(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS

def passable(x, y):
    return grid[x][y] == 0

def grid_neighbors(node):
    """상하좌우 4방향 이동, 비용=1 로 가정"""
    x, y = node
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    result = []
    for dx, dy in dirs:
        nx, ny = x + dx, y + dy
        if in_bounds(nx, ny) and passable(nx, ny):
            result.append(((nx, ny), 1))  # (이웃노드, 비용)
    return result

def manhattan(node, goal):
    """맨해튼 거리 휴리스틱"""
    x1, y1 = node
    x2, y2 = goal
    return abs(x1 - x2) + abs(y1 - y2)


if __name__ == "__main__":
    start = (0, 0)
    goal = (4, 4)

    path = a_star(start, goal, grid_neighbors, manhattan)

    print "경로:", path
    # 경로 시각화
    if path is not None:
        view = []
        for i in xrange(ROWS):
            row = []
            for j in xrange(COLS):
                if (i, j) == start:
                    row.append("S")
                elif (i, j) == goal:
                    row.append("G")
                elif (i, j) in path:
                    row.append("*")
                elif grid[i][j] == 1:
                    row.append("#")
                else:
                    row.append(".")
            view.append(" ".join(row))
        print "\n".join(view)
    else:
        print "경로 없음"
