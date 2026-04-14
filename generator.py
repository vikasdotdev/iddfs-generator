def generate_iddfs():
    code = '''# Graph represented in adjacency list

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

def depth_limited_dfs(node, limit, visited):
    if limit < 0 or node in visited:
        return

    visited.append(node)

    for neighbour in graph[node]:
        depth_limited_dfs(neighbour, limit - 1, visited)


def iterative_deepening_dfs(start, target):
    print("Iterative Deepening Depth First Search\\n")

    for depth in [0, 1, 2]:
        visited = []

        depth_limited_dfs(start, depth, visited)

        print(f"Depth Limit = {depth}")
        print("Nodes explored:", " -> ".join(visited))

        if target in visited:
            print("Target found at this depth")

        print("-" * 40)


iterative_deepening_dfs('A', 'G')
'''

    with open("iddfs_program.py", "w") as f:
        f.write(code)

    print("✅ iddfs_program.py created!")