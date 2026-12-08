graph = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0],
    [0, 1, 1, 0, 0]
]

visited = [0] * 5
queue = [0] * 5

front = 0
rear = 0
start = 0

visited[start] = 1
queue[rear] = start
rear += 1


while front < rear:
    current = queue[front]
    front +=1
    
    print(current, end=" ")
    for i in range(5):
        if graph[current][i] == 1 and visited[i] ==0:
            visited[i] = 1
            queue[rear] = i
            rear += 1
            
            