graph = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0],
    [0, 1, 1, 0, 0]
]

visited = [0] * 5


def dfs(current):
    visited[current] = 1
    print(current, end=" ")
    
    for i in range(5):
        if graph[current][i] == 1 and visited[i] == 0:
            dfs(i)
            

print("DFS Traversal: ", end=" ")
dfs(0)