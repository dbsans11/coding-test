from collections import deque

def solution(x, y, n):
    bfs = deque([(x, 0)])
    visited = {x}
    
    while bfs:
        node, dist = bfs.popleft()
        
        if node == y:
            return dist
        
        for op in [n, node, node * 2]:
            new_node = node + op
            
            if new_node > y:
                continue
            
            if new_node not in visited:
                visited.add(new_node)
                bfs.append((new_node, dist + 1))
    
    return -1