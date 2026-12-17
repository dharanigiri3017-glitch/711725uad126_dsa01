from collections import deque
def flood_fill_bfs(image, sr, sc, color):
    old = image[sr][sc]
    if old == color:
        return image
    
    queue = deque()
    # paint the start cell and add it to the queue
    image[sr][sc] = color
    queue.append((sr, sc))
    
    # while the queue has cells: take one, paint and queue its old-coloured neighbours
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(image) and 0 <= nc < len(image[0]) and image[nr][nc] == old:
                image[nr][nc] = color
                queue.append((nr, nc))
                
    return image
print(flood_fill_bfs([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))

