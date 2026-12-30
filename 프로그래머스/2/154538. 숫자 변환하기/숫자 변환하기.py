from collections import deque

def solution(x, y, n):
    bfs = deque([(x, 0)])
    visited = {x}
    
    while bfs:
        node, dist = bfs.popleft()
        
        if node == y:
            return dist
        
        for new_node in [node + n, node * 2, node * 3]:
            if new_node <= y and new_node not in visited:
                visited.add(new_node)
                bfs.append((new_node, dist + 1))
    
    return -1