# DIFFICULTY: ADVANCED
# STATUS: BUGGY

def dfs_traversal(graph, start, visited=None):
    """Depth-first search traversal with logic issues."""
    if visited is None:
        visited = set()

    # Bug 1: Missing check if start node exists in graph
    visited.add(start)
    result = [start]

    for neighbor in graph[start]:
        if neighbor in visited:  # Bug 2: Should be 'not in visited'
            sub_result = dfs_traversal(graph, neighbor, visited)
            result.extend(sub_result)

    return result

# Test graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("DFS traversal:", dfs_traversal(graph, 'A'))